// ===============================
// Sticky Header
// ===============================

window.addEventListener("scroll", () => {
    const header = document.querySelector("header");

    if (header) {
        header.classList.toggle("sticky", window.scrollY > 50);
    }
});

// ===============================
// Active Navigation
// ===============================

const sections = document.querySelectorAll("section");
const navLinks = document.querySelectorAll("nav a");

window.addEventListener("scroll", () => {

    let current = "";

    sections.forEach(section => {

        const sectionTop = section.offsetTop - 120;

        if (window.scrollY >= sectionTop) {
            current = section.getAttribute("id");
        }

    });

    navLinks.forEach(link => {

        link.classList.remove("active");

        if (link.getAttribute("href") === "#" + current) {
            link.classList.add("active");
        }

    });

});

// ===============================
// Contact Form
// ===============================

const contactForm = document.getElementById("contactForm");
const responseMessage = document.getElementById("responseMessage");

if (contactForm) {

    contactForm.addEventListener("submit", async (e) => {

        e.preventDefault();

        const data = {
            name: contactForm.name.value,
            email: contactForm.email.value,
            subject: contactForm.subject.value,
            message: contactForm.message.value
        };

        try {

            const response = await fetch("/contact", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(data)

            });

            const result = await response.json();

            if (result.success) {

                responseMessage.style.display = "block";
responseMessage.className = "response-message success";
responseMessage.innerHTML =
"✅ Thank you! Your message has been sent successfully.";

setTimeout(() => {
    responseMessage.style.display = "none";
}, 5000);

                contactForm.reset();

            } else {

                responseMessage.style.display = "block";
responseMessage.className = "response-message error";
responseMessage.innerHTML = "❌ " + result.message;

            }

        } catch (error) {

            responseMessage.style.color = "red";
            responseMessage.textContent = "Something went wrong.";

            console.log(error);

        }

    });

}
async function loadVisitors() {

    try {

        const response = await fetch("/visitors");
        const data = await response.json();

        document.getElementById("visitorCount").innerHTML =
            `👀 Visitors: ${data.count}`;

    } catch (error) {
        console.log(error);
    }

}

loadVisitors();