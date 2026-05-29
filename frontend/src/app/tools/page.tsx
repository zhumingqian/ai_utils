"use client";

import { useState } from "react";
import { AppShell } from "@/components/AppShell";

export default function ToolsPage() {
  const [input, setInput] = useState('{"hello":"world"}');
  const [output, setOutput] = useState("");

  const formatJson = () => setOutput(JSON.stringify(JSON.parse(input), null, 2));
  const compressJson = () => setOutput(JSON.stringify(JSON.parse(input)));

  return (
    <AppShell>
      <div className="grid gap-6 lg:grid-cols-2">
        <section className="rounded-2xl border border-white/10 bg-white/5 p-5">
          <h2 className="mb-4 text-lg font-semibold">工具页面</h2>
          <textarea className="min-h-56 w-full rounded-xl border border-white/10 bg-black/30 px-4 py-3" value={input} onChange={(e) => setInput(e.target.value)} />
          <div className="mt-4 flex gap-3">
            <button className="rounded-xl bg-sky-500 px-4 py-3 text-white" onClick={formatJson}>格式化</button>
            <button className="rounded-xl bg-white/10 px-4 py-3 text-white" onClick={compressJson}>压缩</button>
          </div>
        </section>
        <section className="rounded-2xl border border-white/10 bg-white/5 p-5">
          <h2 className="mb-4 text-lg font-semibold">输出</h2>
          <pre className="overflow-x-auto rounded-xl bg-black/30 p-4 text-sm text-slate-200">{output}</pre>
        </section>
      </div>
    </AppShell>
  );
}
