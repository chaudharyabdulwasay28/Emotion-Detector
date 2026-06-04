import { useState } from "react";
import api from "../api/axios";

function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const handleLogin = async () => {
    try {
      const res = await api.post("/login", {
        email,
        password
      });

      // save token
      localStorage.setItem("token", res.data.access_token);

      alert("Login Successful!");
      console.log(res.data);

    } catch (error) {
      alert("Login Failed");
      console.log(error.response?.data);
    }
  };

  return (
    <div>
      <h2>Login Page</h2>

      <input
        placeholder="Email"
        onChange={(e) => setEmail(e.target.value)}
      />

      <br /><br />

      <input
        type="password"
        placeholder="Password"
        onChange={(e) => setPassword(e.target.value)}
      />

      <br /><br />

      <button onClick={handleLogin}>Login</button>
    </div>
  );
}

export default Login;