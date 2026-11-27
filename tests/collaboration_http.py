"""Net collaboration belongs to the recording account, including historical corrections."""
import uuid


def run_collaboration_checks(anonymous, admin, viewer, check):
    def write(client, route, body, method='POST', key=None):
        result = client.call(route, method, body, client.session()['csrf_token'], key=key or str(uuid.uuid4()))
        check(result[0] in [200, 201], 'Prepare collaboration: '+route.split('&')[0]+' status '+str(result[0]))
        return result[1]['data']

    system = write(viewer, 'systems', {'name':'Colaboración de pruebas'})['id']
    material = write(viewer, 'commodities', {'code':'collab_'+uuid.uuid4().hex,'name_es':'Material colaboración'})['id']
    places = [write(viewer,'installations&system_id='+system,{'name':name})['id'] for name in ['Aportes A','Aportes B']]
    for place in places:
        write(viewer,f'requirement&installation_id={place}&commodity_id={material}',{'version':'0','required_quantity':'100','reason':'Prueba colaboración'},'PUT')
    route = 'installation/collaboration&installation_id='+places[0]
    def summary():
        result = viewer.call(route)
        check(result[0] == 200, 'Authenticated member reads collaboration')
        return result[1]['data']
    check(anonymous.call(route)[0] == 401, 'Anonymous collaboration API is denied')
    check(summary()['items'] == [] and summary()['total_quantity'] == '0', 'Empty installation has zero collaboration')
    check('data-collaboration=' not in anonymous.page('/?page=system&id='+system)[1], 'Public HTML does not expose collaboration')
    check('data-collaboration="'+places[0]+'"' in viewer.page('/?page=system&id='+system)[1], 'Member HTML has independent collaboration disclosure')
    check(viewer.call('installation/collaboration&installation_id=0')[0] == 422, 'Invalid collaboration ID rejected')
    check(viewer.call('installation/collaboration&installation_id=999999999')[0] == 404, 'Missing collaboration installation returns 404')
    check(viewer.call(route+'&user_id=1')[0] == 422, 'Collaboration query rejects unsupported account selector')
    check(viewer.call(route,'POST',{},viewer.session()['csrf_token'])[0] == 405, 'Collaboration is read only')
    commander = viewer.call('logistics/options')[1]['data']['commanders'][0]['id']
    key = str(uuid.uuid4())
    original = write(viewer,f'deliveries&installation_id={places[0]}&commodity_id={material}',{'quantity':'120','commander_id':commander},key=key)
    write(viewer,f'deliveries&installation_id={places[0]}&commodity_id={material}',{'quantity':'120','commander_id':commander},key=key)
    second = write(admin,f'deliveries&installation_id={places[0]}&commodity_id={material}',{'quantity':'30','commander_id':commander})
    write(admin,f'deliveries&installation_id={places[1]}&commodity_id={material}',{'quantity':'90'})
    account = viewer.session()['user']['id']; other = admin.session()['user']['id']
    data = summary()
    check(data['installation_id']==places[0] and data['total_quantity']=='150', 'Total includes surplus once and excludes other installations')
    check([(r['user_id'],r['delivered_quantity']) for r in data['items']]==[(account,'120'),(other,'30')], 'Same commander yields distinct recording accounts ordered by contribution')
    write(admin,'movement/withdraw&id='+original['id'],{'quantity':'20','confirmed':True,'reason':'Corrección por otra cuenta'})
    data = summary()
    check(data['total_quantity']=='130' and data['items'][0]['delivered_quantity']=='100' and data['items'][1]['delivered_quantity']=='30', 'Cross-account partial correction reduces original contributor only')
    write(viewer,'movement/withdraw&id='+second['id'],{'quantity':'30','confirmed':True,'reason':'Corrección total'})
    check([(r['user_id'],r['delivered_quantity']) for r in summary()['items']]==[(account,'100')], 'Fully reversed contribution disappears without crediting corrector')
    for client in [viewer,admin]:
        write(client,f'deliveries&installation_id={places[1]}&commodity_id={material}',{'quantity':'9223372036854775807'})
    precise = viewer.call('installation/collaboration&installation_id='+places[1])[1]['data']
    check(precise['total_quantity']=='18446744073709551704' and all(isinstance(r['delivered_quantity'],str) for r in precise['items']), 'Collaboration preserves exact aggregate beyond unsigned BIGINT')
    version = viewer.call('installation&id='+places[0])[1]['data']['version']
    write(viewer,'installation/status&id='+places[0],{'construction_status':'completed','version':version,'reason':'Fin de prueba','confirmed':True},'PATCH')
    check(summary()['total_quantity']=='100', 'Completed installation retains collaboration')
