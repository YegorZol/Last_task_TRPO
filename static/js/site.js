const search = document.querySelector('#service-search');
if (search) {
    const cards = [...document.querySelectorAll('.service')];
    const status = document.querySelector('#search-status');
    search.closest('.search').hidden = false;
    function filterServices() {
        const query = search.value.trim().toLocaleLowerCase('ru');
        let count = 0;
        cards.forEach(card => {
            card.hidden = !card.textContent.toLocaleLowerCase('ru').includes(query);
            if (!card.hidden) count++;
        });
        status.textContent = count ? `Найдено: ${count} из ${cards.length}` : 'Ничего не найдено.';
    }
    search.addEventListener('input', filterServices);
    filterServices();
}
document.querySelectorAll('[data-confirm]').forEach(button => {
    button.addEventListener('click', event => {
        if (!window.confirm('Удалить заявку?')) event.preventDefault();
    });
});
