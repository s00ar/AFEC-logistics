<dialog id="quick-material-panel" class="stock-panel" aria-labelledby="quick-material-title" <?php if($page==='wishlist'): ?>data-quick-list data-quick-installation=""<?php endif ?>>
    <div class="dialog-heading"><div><p class="eyebrow" data-quick-installation-name></p><h2 id="quick-material-title"></h2></div><button type="button" class="button-quiet" data-quick-close aria-label="Cerrar panel de stock">×</button></div>
    <?php if($page==='wishlist'): ?><details class="stock-list-settings" data-quick-config><summary>Comandante y palada</summary><?php $installation=['name'=>'el destino seleccionado']; require __DIR__.'/quick-load-toolbar.php'; ?></details><?php endif ?>
    <p class="muted" data-quick-identity></p>
    <p>Pendiente: <strong data-quick-remaining></strong> t</p>
    <section class="stock-operation"><h3>Palada</h3><div class="stock-stepper"><button type="button" class="button-quiet" data-quick="subtract-load" aria-label="Restar una palada">−</button><span class="stock-load-quantity" data-quick-load-label></span><button type="button" class="button-primary" data-quick="add-load" aria-label="Sumar una palada">+</button></div></section>
    <section class="stock-operation"><h3>Cantidad (t)</h3><label class="sr-only" for="quick-manual-quantity">Cantidad en toneladas</label><div class="stock-stepper"><button type="button" class="button-quiet" data-quick="subtract" aria-label="Restar cantidad al stock">−</button><input id="quick-manual-quantity" data-quick-quantity type="number" min="1" step="1" max="9223372036854775807" inputmode="numeric" placeholder="Toneladas"><button type="button" class="button-primary" data-quick="add" aria-label="Sumar cantidad al stock">+</button></div><button type="button" class="button-primary stock-complete-action" data-quick="add-remaining">Cargar faltante (<span data-quick-remaining>0</span> t)</button><p class="muted">+ suma al stock entregado; − resta mediante una corrección. Enter suma la cantidad indicada. Cargar faltante solicita confirmación antes de completar esta mercancía.</p></section>
    <p data-quick-drawer-status role="status" aria-live="polite"></p>
    <?php if($canPlan && $page!=='wishlist'): ?><details class="stock-planning"><summary>Objetivo y cambios</summary><div class="row-actions"><button type="button" class="button-quiet" data-stock-planning data-action="requirement-edit">Editar objetivo</button><button type="button" class="button-quiet" data-stock-planning data-action="requirement-archive">Retirar objetivo</button><button type="button" class="button-quiet" data-stock-planning data-action="history">Ver cambios</button></div></details><?php endif ?>
</dialog>
<dialog id="quick-remaining-confirmation" class="editor-dialog stock-confirmation" aria-labelledby="quick-remaining-title" aria-describedby="quick-remaining-description">
    <h2 id="quick-remaining-title">Confirmar carga del faltante</h2>
    <p id="quick-remaining-description" data-quick-confirm-description></p>
    <p class="muted">Si otra persona registró una entrega, se cargará el faltante actualizado.</p>
    <form method="dialog" class="dialog-actions">
        <button type="submit" class="button-quiet" value="cancel" autofocus>Cancelar</button>
        <button type="submit" class="button-primary" value="confirm">Confirmar carga</button>
    </form>
</dialog>
