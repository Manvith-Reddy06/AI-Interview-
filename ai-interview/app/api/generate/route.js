import { NextResponse } from "next/server";

export async function POST(req) {
  const body = await req.json();

  // Forward request to FastAPI
  const res = await fetch("http://127.0.0.1:8000/generate-questions", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

  const data = await res.json();
  return NextResponse.json(data);
}
