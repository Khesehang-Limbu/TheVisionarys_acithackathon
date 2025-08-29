window.addEventListener("load", () => {
    const loadingScreen = document.getElementById("loading-screen");
    const container = document.getElementById("main");

    setTimeout(() => {
        loadingScreen.classList.add("fade-out");
        container.style.display = "block";
    }, 1000);
});


const signUpButton = document.getElementById("signUp");
const signInButton = document.getElementById("signIn");
const container = document.getElementById("form-wrapper");

if (signUpButton) {
    signUpButton.addEventListener("click", () => {
        container.classList.add("right-panel-active");
    });
}

if (signInButton) {
    signInButton.addEventListener("click", () => {
        container.classList.remove("right-panel-active");
    });
}