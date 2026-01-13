import { Button } from "@/components/ui/button";
import { SignedIn, SignedOut, SignInButton } from "@clerk/nextjs";
import Image from "next/image";
import StartInterview from "./components/StartInterview";
import {
  Dialog,
  DialogTrigger,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
} from "@/components/ui/dialog";
// import { Button } from "@/components/ui/button";
export default function Home() {
  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="text-center">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            Welcome to AI Interview
          </h1>
          <p className="text-xl text-gray-600 mb-8">
            Your AI-powered interview platform
          </p>

          <SignedOut>
            <div className="bg-white rounded-lg shadow-md p-8 max-w-md mx-auto">
              <h2 className="text-2xl font-semibold text-gray-900 mb-4">
                Get Started
              </h2>
              <p className="text-gray-600 mb-6">
                Sign in or create an account to start your AI interview
                experience.
              </p>
              <SignInButton mode="modal">
                <div className="space-y-4 ">
                  <Button className="w-full cursor-pointer" variant="default">
                    Sign In to Continue
                  </Button>
                </div>
              </SignInButton>
            </div>
          </SignedOut>
          <SignedIn>
            <StartInterview />
          </SignedIn>
        </div>
      </div>
    </div>
  );
}
