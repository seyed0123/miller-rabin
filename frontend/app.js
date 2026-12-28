"use strict";
const form = document.querySelector("#experiment");
const results = document.querySelector("#results");
const message = document.querySelector("#message");
const button = document.querySelector("#run");
const names = {fermat: "آزمون فرما", miller_rabin: "آزمون میلر–رابین"};
const labels = {prime: "قطعاً اول", probably_prime: "احتمالاً اول", composite: "قطعاً مرکب", not_prime: "اول نیست"};
const keys = {base: "پایه", gcd: "ب.م.م", exponent: "توان", value: "باقی‌مانده", s: "s", d: "d"};
function digits(value) {
  return value.trim().replace(/[۰-۹]/g, c => String("۰۱۲۳۴۵۶۷۸۹".indexOf(c)))
    .replace(/[٠-٩]/g, c => String("٠١٢٣٤٥٦٧٨٩".indexOf(c)));
}
function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}
function render(result) {
  const card = element("article", undefined, "result");
  card.append(element("h2", names[result.algorithm]), element("span", labels[result.status], `badge ${result.status}`), element("p", result.explanation));
  const data = element("dl");
  const rows = [["عدد", result.n], ["دور درخواستی / اجراشده", `${result.requested_rounds} / ${result.executed_rounds}`],
    ["زمان اجرا", `${result.elapsed_ms.toFixed(3)} میلی‌ثانیه`], ["پایه‌ها", result.bases.join("، ") || "بدون انتخاب پایه"],
    ["کران خطا", result.error_bound || "برای این اجرا ارائه نمی‌شود"]];
  for (const [label, value] of rows) data.append(element("dt", label), element("dd", value));
  card.append(data, element("p", result.error_note));
  const details = element("details");
  details.append(element("summary", "مشاهده مراحل محاسبه"));
  const list = element("ol");
  for (const step of result.steps) {
    const values = Object.entries(step).filter(([key]) => key !== "message").map(([key, value]) => `${keys[key] || key}: ${value}`).join("، ");
    list.append(element("li", `${step.message} ${values}`));
  }
  details.append(list); card.append(details); results.append(card);
}
form.addEventListener("submit", async event => {
  event.preventDefault();
  message.className = ""; message.textContent = "در حال اجرای آزمایش…";
  results.replaceChildren(); button.disabled = true; results.setAttribute("aria-busy", "true");
  const algorithm = document.querySelector("#algorithm").value;
  const seed = digits(document.querySelector("#seed").value);
  const payload = {n: digits(document.querySelector("#number").value), k: Number(document.querySelector("#rounds").value), algorithm, seed: seed || null};
  try {
    const response = await fetch(algorithm === "compare" ? "/api/compare" : "/api/test", {
      method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "اجرای درخواست ناموفق بود.");
    for (const result of (data.results || [data])) render(result);
    message.textContent = "آزمایش پایان یافت.";
  } catch (error) {
    message.className = "error";
    message.textContent = error instanceof TypeError ? "ارتباط با سرور برقرار نشد؛ اجرای Backend را بررسی کنید." : error.message;
  } finally {
    button.disabled = false; results.setAttribute("aria-busy", "false");
  }
});
