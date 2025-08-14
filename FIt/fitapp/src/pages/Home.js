import { useState } from "react";

function Home() {
  let[exp,setExp]=useState("");
  return (
    <>
      <h1>I am a Home Page</h1>
      <p>year of experience</p>
      <p><input type="text" onChange={(ev)=>{
        setExp(ev.target.value);
      }}></input></p>
      <p><button>predict</button></p>
      </>
      )
}
export default Home;