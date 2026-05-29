"use client";

import { useState } from "react";
import { AppShell } from "@/components/AppShell";
import { MarkdownViewer } from "@/components/MarkdownViewer";
import { improveApi, reportApi, summaryApi } from "@/lib/api";

export default function DocsPage() {
  const [tab, setTab] = useState<"report" | "summary" | "improve">("report");
  const [output, setOutput] = useState("");
  const [loading, setLoading] = useState(false);

  const run = async () => {
    setLoading(true);
    try {
      if (tab === "report") {
        const res = await reportApi({ weekly_work: "完成接口开发", problems: "暂无", next_plan: "继续优化" });
        setOutput(res.data?.content ?? "");
      } else if (tab === "summary") {
        const res = await summaryApi({ content: "这里是一段长文本。" });
        setOutput(res.data?.content ?? "");
      } else {
        const res = await improveApi({ content: "帮我优化这段文字", style: "formal" });
        setOutput(res.data?.content ?? "");
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <AppShell>
      <div className="grid gap-6 lg:grid-cols-[280px_1fr]">
        <aside className="rounded-2xl border border-white/10 bg-white/5 p-5">
          <h2 className="mb-4 text-lg font-semibold">文档生成</h2>
          <div className="space-y-2">
            {(["report", "summary", "improve"] as const).map((item) => (
              <button key={item} className={`w-full rounded-xl px-4 py-3 text-left ${tab === item ? "bg-sky-500 text-white" : "bg-black/20 text-slate-300"}`} onClick={() => setTab(item)}>
                {item}
              </button>
            ))}
          </div>
          <button className="mt-4 rounded-xl bg-sky-500 px-4 py-3 font-medium text-white disabled:opacity-50" onClick={run} disabled={loading}>
            {loading ? "生成中..." : "运行示例"}
          </button>
        </aside>
        <section>
          <MarkdownViewer content={output || "这里将展示 Markdown 结果"} />
        </section>
      </div>
    </AppShell>
  );
}
