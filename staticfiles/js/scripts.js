document.addEventListener('DOMContentLoaded', () => {
    const buttons = document.querySelectorAll('.btn-gradient, .genre-badge');
    setInterval(() => {
        buttons.forEach(btn => {
            btn.style.background = `linear-gradient(45deg, ${randomColor()}, ${randomColor()})`;
        });
    }, 3000);
});

function randomColor() {
    const letters = '0123456789ABCDEF';
    let color = '#';
    for (let i = 0; i < 6; i++) {
        color += letters[Math.floor(Math.random() * 16)];
    }
    return color;
}




//     // Real-time search (harflar aralashsa ham)
// document.addEventListener("DOMContentLoaded", () => {
//     const searchInput = document.querySelector("input[name='q']");
//     const cards = document.querySelectorAll(".movie-card");

//     if (searchInput) {
//         searchInput.addEventListener("keyup", () => {
//             const val = searchInput.value.toLowerCase();
//             cards.forEach(card => {
//                 const title = card.querySelector(".card-title").textContent.toLowerCase();
//                 card.closest(".col-md-4").style.display = title.includes(val) ? "" : "none";
//             });
//         });
//     }
// });

