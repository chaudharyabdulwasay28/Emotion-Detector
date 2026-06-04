import { useState } from "react";
import api from "../api/axios";

function Journal() {
  const [title, setTitle] = useState("");
  const [content, setContent] = useState("");

  // ✅ CREATE JOURNAL FUNCTION
  const createJournal = async () => {
    try {
      const token = localStorage.getItem("token");

      const res = await api.post(
        "/journals",
        {
          title: title,
          content: content
        },
        {
          headers: {
            Authorization: `Bearer ${token}`
          }
        }
      );

      alert("Journal Created Successfully!");
      console.log(res.data);

      // clear inputs after success
      setTitle("");
      setContent("");

    } catch (error) {
      console.log(error);
      alert("Failed to create journal");
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Create Journal</h2>

      <input
        placeholder="Title"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
      />

      <br /><br />

      <textarea
        placeholder="Content"
        value={content}
        onChange={(e) => setContent(e.target.value)}
      />

      <br /><br />

      {/* ✅ BUTTON CONNECTED TO FUNCTION */}
      <button onClick={createJournal}>
        Create Journal
      </button>
    </div>
  );
}

export default Journal;