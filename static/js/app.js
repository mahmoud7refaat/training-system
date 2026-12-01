document.addEventListener("DOMContentLoaded", function () {
    setTimeout(function () {
        document.querySelectorAll(".message").forEach(function (message) {
            message.style.display = "none";
        });
    }, 3000);
});
