// Small JavaScript interaction: ask before removing an item from the cart.
document.addEventListener("DOMContentLoaded", function () {
    const removeLinks = document.querySelectorAll(".remove-link");
    removeLinks.forEach(function (link) {
        link.addEventListener("click", function (event) {
            const confirmed = window.confirm("Remove this product from your cart?");
            if (!confirmed) event.preventDefault();
        });
    });
});
