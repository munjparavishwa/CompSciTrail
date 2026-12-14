document.addEventListener("click", function (event) {

    const button = event.target.closest("[data-action]");

    if (!button) {
        return;
    }

    if (button.dataset.action === "open-dialog") {

        const dialog = document.getElementById("demoDialog");

        if (dialog) {
            dialog.showModal();
        }
    }
});