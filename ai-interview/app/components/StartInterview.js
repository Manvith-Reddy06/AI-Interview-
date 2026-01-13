"use client";
import React, { useState } from "react";
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { useRouter } from "next/navigation";
// import { useRouter } from "next/navigation";
function StartInterview() {
  const [DialogBox,SetDialogBox]=useState(true);
  const [JobPosition, SetJobPosition] = useState("");
  const [JobDescription, SetJobDescription] = useState("");
  const [Experience, SetExperience] = useState("");
  const router=useRouter();
  const onsubmit = async (e) => {
    // Handle form submission
    e.preventDefault();
    console.log("Job Position:", JobPosition);
    console.log("Job Description:", JobDescription);
    console.log("Experience:", Experience);
    const PayLoad={
      job_position : JobPosition,
      job_description : JobDescription,
      experience : Experience,
      mock_id : crypto.randomUUID()

    };
    //sending data to backend fastapi
    const res=  await fetch("/api/generate",{
      method:"POST",
      headers:{"content-type":"application/json"},
      body:JSON.stringify(PayLoad)
    })
    const data = await res.json();
    if(data!=null){
      // SetDialogBox(false);
      router.push('/components/Interview/'+data?.MockId)
    }
    console.log(data);


  }
  return (
    <Dialog>
      <div className="bg-white rounded-lg shadow-md p-8 max-w-2xl mx-auto">
        <h2 className="text-2xl font-semibold text-gray-900 mb-4">
          Ready to Start Your Interview?
        </h2>
        <p className="text-gray-600 mb-6">
          You're successfully signed in! Click below to begin your AI
          interview session.
        </p>
        <DialogTrigger asChild>
          <Button className="w-full hover:scale-105 cursor-pointer" >
            Start Interview
          </Button>
          
        </DialogTrigger>
        <DialogContent>
          <form onSubmit={onsubmit}>
          <DialogHeader>
            <DialogTitle className="font-bold text-2xl text-indigo-700 justify-center flex">
              Tell us about your interview
            </DialogTitle>
            <p className="font-bold text-xl my-4">Enter Job Position</p>
            <Input placeholder="Job Position" required onChange={(e) => SetJobPosition(e.target.value)} />
            <p className="font-bold text-xl my-4">Job Description/Tech Stack</p>
            <Textarea placeholder="ex: React, Node.js, AWS" required onChange={(e) => SetJobDescription(e.target.value)} />
            <p className="font-bold text-xl my-4">Experience</p>
            <Input placeholder="Experience" type="number" max="50" required onChange={(e) => SetExperience(e.target.value)} />
            <DialogDescription className="text-gray-700 mt-2">
              Share the role and company details so we can tailor your mock
              interview experience.
            </DialogDescription>
            <Button className="w-full mt-6 hover:scale-105 cursor-pointer" type="submit">
              Submit
            </Button>
          </DialogHeader>
          </form>
        </DialogContent>
      </div>
    </Dialog>
  );
}

export default StartInterview;
