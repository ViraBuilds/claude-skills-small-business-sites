/* ============================================================
   SITE_CONFIG — the ONLY place you edit.

   EXAMPLE CONTENT BELOW IS FOR A FICTIONAL BUSINESS.
   "Forresters Barbers" in Barnstaple does not exist as described
   here. Before you publish for a real business, replace EVERY
   value: name, tagline, services, prices, hours, address, phone,
   email and booking URL. Never publish the example data.
   ============================================================ */

const SITE_CONFIG = {
  // --- identity ---
  name: "Forresters Barbers", // EXAMPLE — fictional shop
  tagline: "Traditional barbering in Barnstaple — walk in, sit down, leave sharp.", // EXAMPLE
  accent: "#0f766e", // brand colour; keep the fallback --accent at the top of styles.css the same

  // --- contact (all EXAMPLE values — replace every one) ---
  phoneDisplay: "01271 000 000", // shown as text
  phoneTel: "tel:+441271000000", // tel: link, no spaces
  email: "hello@example.com",
  address: "1 Example Street, Barnstaple, Devon, EX00 0AA", // EXAMPLE

  // --- booking ---
  // The business's real booking page (Booksy, Fresha, Calendly or similar).
  // If there is no booking page, use the tel: link or keep "#contact" —
  // the button then scrolls to the contact section.
  bookingUrl: "#contact",
  bookingLabel: "Book now",

  // --- services: prices as plain text lines ---
  services: [
    { name: "Classic cut", price: "£18" },
    { name: "Skin fade", price: "£20" },
    { name: "Cut and beard trim", price: "£26" },
    { name: "Beard trim and shape", price: "£12" },
    { name: "Hot towel shave", price: "£22" },
    { name: "Child's cut (under 12)", price: "£14" }
  ],

  // --- hours: one row per line, "Closed" for shut days ---
  hours: [
    { day: "Monday", time: "Closed" },
    { day: "Tuesday", time: "9:00 - 17:30" },
    { day: "Wednesday", time: "9:00 - 17:30" },
    { day: "Thursday", time: "9:00 - 17:30" },
    { day: "Friday", time: "9:00 - 18:00" },
    { day: "Saturday", time: "8:30 - 16:00" },
    { day: "Sunday", time: "Closed" }
  ],

  // --- about: two or three plain sentences (EXAMPLE text) ---
  about: "Forresters Barbers is a fictional example shop used by this template. Replace this paragraph with two or three plain sentences about the real business: what it does, who it is for, and anything that makes it worth a visit."
};

/* ============================================================
   Rendering — you should not need to touch anything below.
   ============================================================ */

function setText(id, value) {
  const el = document.getElementById(id);
  if (el && value) {
    el.textContent = value;
  }
}

function setHref(id, value) {
  const el = document.getElementById(id);
  if (el && value) {
    el.setAttribute("href", value);
  }
}

function renderServices() {
  const list = document.getElementById("services-list");
  if (!list) {
    return;
  }
  SITE_CONFIG.services.forEach(function (item) {
    const li = document.createElement("li");
    const name = document.createElement("span");
    name.className = "price-name";
    name.textContent = item.name;
    const price = document.createElement("span");
    price.className = "price-value";
    price.textContent = item.price; // plain text, never an image or a PDF
    li.appendChild(name);
    li.appendChild(price);
    list.appendChild(li);
  });
}

function renderHours() {
  const list = document.getElementById("hours-list");
  if (!list) {
    return;
  }
  SITE_CONFIG.hours.forEach(function (row) {
    const dt = document.createElement("dt");
    dt.textContent = row.day;
    const dd = document.createElement("dd");
    dd.textContent = row.time;
    if (row.time === "Closed") {
      dd.className = "closed";
    }
    list.appendChild(dt);
    list.appendChild(dd);
  });
}

function render() {
  setText("site-name", SITE_CONFIG.name);
  setText("site-tagline", SITE_CONFIG.tagline);
  setText("about-text", SITE_CONFIG.about);
  setText("contact-address", SITE_CONFIG.address);
  setText("footer-name", SITE_CONFIG.name);
  setText("footer-year", String(new Date().getFullYear()));

  // one-tap call: tel: link with no spaces
  setText("call-button", "Call " + SITE_CONFIG.phoneDisplay);
  setHref("call-button", SITE_CONFIG.phoneTel);
  setText("contact-phone", SITE_CONFIG.phoneDisplay);
  setHref("contact-phone", SITE_CONFIG.phoneTel);

  // email as mailto:
  setText("contact-email", SITE_CONFIG.email);
  setHref("contact-email", "mailto:" + SITE_CONFIG.email);

  // map link built from the address
  const mapsUrl =
    "https://www.google.com/maps/search/?api=1&query=" +
    encodeURIComponent(SITE_CONFIG.address);
  setHref("contact-map", mapsUrl);

  // booking button: real booking page, tel: link, or scroll to contact
  const isAnchor = SITE_CONFIG.bookingUrl.charAt(0) === "#";
  setHref("booking-link", SITE_CONFIG.bookingUrl);
  setText("booking-link", SITE_CONFIG.bookingLabel);
  setHref("contact-booking", SITE_CONFIG.bookingUrl);
  setText("contact-booking", SITE_CONFIG.bookingLabel);
  const bookingRow = document.getElementById("contact-booking-row");
  if (bookingRow) {
    bookingRow.hidden = isAnchor;
  }

  renderServices();
  renderHours();

  // brand colour
  if (SITE_CONFIG.accent) {
    document.documentElement.style.setProperty("--accent", SITE_CONFIG.accent);
  }

  // title and description
  document.title = SITE_CONFIG.name;
  const meta = document.querySelector('meta[name="description"]');
  if (meta && SITE_CONFIG.tagline) {
    meta.setAttribute("content", SITE_CONFIG.name + " — " + SITE_CONFIG.tagline);
  }
}

document.addEventListener("DOMContentLoaded", render);
