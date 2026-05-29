"use client";

import { useState } from "react";
import { AppShell } from "@/components/AppShell";
import { MarkdownViewer } from "@/components/MarkdownViewer";
import { generateCodeApi } from "@/lib/api";

export default function CodePage() {
  const [language, setLanguage] = useState("Python");
  const [requirement, setRequirement] = useState("写一个异步函数用于查询用户信息");
  const [result, setResult] = useState("");

  const generate = async () => {
    const res = await generateCodeApi({ language, requirement });
    setResult(res.data?.content ?? "");
  };

  return (
    <AppShell>
      <div className="grid gap-6 lg:grid-cols-2">
        <section className="rounded-2xl border border-white/10 bg-white/5 p-5">
          <h2 className="mb-4 text-lg font-semibold">代码生成</h2>
          <input className="mb-4 w-full rounded-xl border border-white/10 bg-black/30 px-4 py-3" value={language} onChange={(e) => setLanguage(e.target.value)} />
          <textarea className="min-h-56 w-full rounded-xl border border-white/10 bg-black/30 px-4 py-3" value={requirement} onChange={(e) => setRequirement(e.target.value)} />
          <button className="mt-4 rounded-xl bg-sky-500 px-4 py-3 font-medium text-white" onClick={generate}>生成代码</button>
        </section>
        <section>
          <MarkdownViewer content={result || "这里将展示代码生成结果"} />
        </section>
      </div>
    </AppShell>
  );
}
