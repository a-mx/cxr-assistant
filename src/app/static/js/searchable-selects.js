document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll("select.searchable-select").forEach((select) => {
        new TomSelect(select, {
            create: false,
            allowEmptyOption: true,
        });
    });
});