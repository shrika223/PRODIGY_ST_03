
# PRODIGY INFOTECH  
## Task‑03: Login Test Suite – Swag Labs  

### 🔗 Demo Website  
[https://www.saucedemo.com](https://www.saucedemo.com)  

---

### 🧪 Test Case Table  

| ID   | Scenario              | Input                                      | Expected Result                                      |
|------|-----------------------|--------------------------------------------|------------------------------------------------------|
| TC‑01 | Valid Login           | Username = `standard_user`<br>Password = `secret_sauce` | Redirected to inventory page                         |
| TC‑02 | Invalid Login         | Username = `wrong_user`<br>Password = `wrong_pass`   | Error message: *“Epic sadface…”*                     |
| TC‑03 | Empty Fields          | Username = `""`<br>Password = `""`                  | Error message: *“Username is required.”*             |
| TC‑04 | Locked Out User       | Username = `locked_out_user`<br>Password = `secret_sauce` | Error message: *“User locked out.”*                  |
| TC‑05 | Problem User          | Username = `problem_user`<br>Password = `secret_sauce` | Login works but product images broken (UI issue)     |

---

### 📌 Conclusion  
This suite validates login functionality by covering successful login, invalid credentials, empty fields, and special user scenarios.  
