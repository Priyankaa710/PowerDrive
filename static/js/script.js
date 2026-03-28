const viewAllBtn = document.getElementById('viewAllBtn');
const clientContainer = document.getElementById('clientContainer');
let expanded = false;

viewAllBtn.addEventListener('click', (e) => {
  e.preventDefault();
  if (!expanded) {
    clientContainer.innerHTML += `
      <div class="client-card">
        <div class="client-logo">
          <img src="https://upload.wikimedia.org/wikipedia/commons/1/12/Hyundai_logo.svg" alt="Hyundai">
        </div>
        <h6>Hyundai</h6>
      </div>

      <div class="client-card">
        <div class="client-logo">
          <img src="https://upload.wikimedia.org/wikipedia/commons/3/3e/MG_Motor_logo.svg" alt="MG">
        </div>
        <h6>MG Motors</h6>
      </div>
    `;
    viewAllBtn.textContent = "View Less";
  } else {
    clientContainer.innerHTML = `
      <div class="client-card">
        <div class="client-logo">
          <img src="../images/car_logo/tesla.png" alt="Tesla">
        </div>
        <h6>Tesla</h6>
      </div>

      <div class="client-card">
        <div class="client-logo">
          <img src="../images/car_logo/audi.png" alt="Audi">
        </div>
        <h6>Audi</h6>
      </div>

      <div class="client-card">
        <div class="client-logo">
          <img src="../images/car_logo/tata.png" alt="Tata Motors">
        </div>
        <h6>Mahindra</h6>
      </div>

      <div class="client-card">
        <div class="client-logo">
          <img src="../images/car_logo/mahindra.png" alt="Mahindra">
        </div>
        <h6>Mahindra</h6>
      </div>

      <div class="client-card">
        <div class="client-logo">
          <img src="../images/car_logo/byd.png" alt="BYD">
        </div>
        <h6>BYD</h6>
      </div>
    `;
    viewAllBtn.textContent = "View All";
  }
  expanded = !expanded;
});




/* login page */
    function switchTab(tab){
      document.getElementById("tab-login").classList.remove("active");
      document.getElementById("tab-signup").classList.remove("active");
      document.getElementById(`tab-${tab}`).classList.add("active");

      if(tab === "signup"){
        document.getElementById("login-form").classList.add("hidden");
        document.getElementById("signup-wrapper").classList.remove("hidden");
        document.querySelector(".slide-box").style.transform = "translateX(0%)";
      } else {
        document.getElementById("login-form").classList.remove("hidden");
        document.getElementById("signup-wrapper").classList.add("hidden");
      }
    }

    function nextStep(){
      let name = document.getElementById("name");
      let email = document.getElementById("email");

      let valid = true;

      if(name.value.trim()===""){
        document.getElementById("e_name").innerText="Name is required";
        valid=false;
      } else {document.getElementById("e_name").innerText="";}

      let emailPattern=/^[^@\s]+@[^@\s]+\.[^@\s]+$/;
      if(!emailPattern.test(email.value)){
        document.getElementById("e_email").innerText="Invalid email";
        valid=false;
      } else {document.getElementById("e_email").innerText="";}

      if(valid){
        document.querySelector(".slide-box").style.transform="translateX(-50%)";
      }
    }

    function submitSignup(){
      let pass=document.getElementById("password");
      let confirm=document.getElementById("confirm");

      let valid=true;

      if(pass.value.length < 6){
        document.getElementById("e_pass").innerText="Min 6 characters";
        valid=false;
      } else {document.getElementById("e_pass").innerText="";}

      if(pass.value !== confirm.value){
        document.getElementById("e_confirm").innerText="Passwords do not match";
        valid=false;
      } else {document.getElementById("e_confirm").innerText="";}

      if(valid){
        alert("Signup Successful!");
      }
    }