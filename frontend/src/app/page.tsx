"use client";

import { useState } from "react";
import { AppShell } from "@/components/AppShell";
import { MarkdownViewer } from "@/components/MarkdownViewer";
import { chatApi } from "@/lib/api";

export default function HomePage() {
  const [content, setContent] = useState("");
  const [systemPrompt, setSystemPrompt] = useState("你是一个资深 Python 后端工程师");
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    setLoading(true);
    try {
      const res = await chatApi({ content, system_prompt: systemPrompt });
      setResult(res.data?.content ?? "");
    } finally {
      setLoading(false);
    }
  };

  return (
    <AppShell>
      <div className="grid gap-6 lg:grid-cols-2">
        <section className="rounded-2xl border border-white/10 bg-white/5 p-5">
          <h2 className="mb-4 text-lg font-semibold">AI 聊天</h2>
          <div className="space-y-4">
            <input className="w-full rounded-xl border border-white/10 bg-black/30 px-4 py-3" value={systemPrompt} onChange={(e) => setSystemPrompt(e.target.value)} />
            <textarea className="min-h-56 w-full rounded-xl border border-white/10 bg-black/30 px-4 py-3" value={content} onChange={(e) => setContent(e.target.value)} placeholder="输入你的问题" />
            <button className="rounded-xl bg-sky-500 px-4 py-3 font-medium text-white disabled:opacity-50" onClick={handleSubmit} disabled={loading}>
              {loading ? "生成中..." : "发送"}
            </button>
          </div>
        </section>
        <section>
          <h2 className="mb-4 text-lg font-semibold">结果</h2>
          <MarkdownViewer content={result || "等待生成结果..."} />
        </section>
      </div>
    </AppShell>
  );
}
