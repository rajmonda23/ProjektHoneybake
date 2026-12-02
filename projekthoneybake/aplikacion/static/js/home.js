const params = new URLSearchParams(window.location.search);

const produkti = params.get("produkt");

if (produkti) {
    const select = document.getElementById("order");

    if (select) {
        select.value = produkti;
    }
}