const tabs = document.querySelectorAll(".role-tab");
const form = document.querySelector("#login-form");
const phoneInput = document.querySelector("#phone");
const passwordInput = document.querySelector("#password");
const message = document.querySelector("#form-message");
const roleLabel = document.querySelector("#role-label");
const loginCard = document.querySelector(".login-card");
const successView = document.querySelector("#success-view");
const successRole = document.querySelector("#success-role");
const successCopy = document.querySelector("#success-copy");
const backButton = document.querySelector("#back-button");

const roleText = {
  teacher: {
    label: "教室端登录",
    success: "教室端",
    copy: "已进入教室端工作台。"
  },
  student: {
    label: "学生端登录",
    success: "学生端",
    copy: "已进入学生端学习中心。"
  }
};

let currentRole = "teacher";

tabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    currentRole = tab.dataset.role;
    tabs.forEach((item) => {
      const active = item === tab;
      item.classList.toggle("active", active);
      item.setAttribute("aria-selected", String(active));
    });
    roleLabel.textContent = roleText[currentRole].label;
    message.textContent = "";
  });
});

form.addEventListener("submit", (event) => {
  event.preventDefault();

  const phone = phoneInput.value.trim();
  const password = passwordInput.value.trim();

  if (!/^1\d{10}$/.test(phone)) {
    message.textContent = "请输入正确的 11 位手机号。";
    phoneInput.focus();
    return;
  }

  if (password.length < 6) {
    message.textContent = "密码至少需要 6 位。";
    passwordInput.focus();
    return;
  }

  message.textContent = "";
  successRole.textContent = roleText[currentRole].success;
  successCopy.textContent = roleText[currentRole].copy;
  loginCard.classList.add("hidden");
  successView.classList.remove("hidden");
});

backButton.addEventListener("click", () => {
  successView.classList.add("hidden");
  loginCard.classList.remove("hidden");
  passwordInput.value = "";
  passwordInput.focus();
});
