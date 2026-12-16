/* Nordic Hub: shared settings for all pages. Events, dates and prices are managed in /admin. */
window.SITE = {
  email: "info@nordichub.es",
  // Booking backend (Google Apps Script web app, ends with /exec)
  formEndpoint: "https://script.google.com/macros/s/AKfycbwFjmxOAAsybI0K1K-Cllky5wFe0ZHpmXfb2xNxN98K8FtQurYpT6ikaNzEnBBw9-6C2w/exec",
  // Optional default payment link (Stripe/SumUp). Empty = you send the link yourself from admin.
  paymentLink: ""
};
