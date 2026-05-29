"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import classNames from "classnames";

const navItems = [
  { href: "/", label: "AI聊天" },
  { href: "/docs", label: "文档生成" },
  { href: "/tools", label: "工具" },
  { href: "/code", label: "代码生成" },
];

export function AppShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();

  return (
    <div className="min-h-screen text-slate-100">
      <header className="border-b border-white/10 bg-black/20 backdrop-blur">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
          <div>
            <h1 className="text-xl font-semibold">Personal AI Work OS</h1>
            <p className="text-sm text-slate-400">轻量、实用、可扩展</p>
          </div>
          <nav className="flex gap-2">
            {navItems.map((item) => (
              <Link
                key={item.href}
                href={item.href}
                className={classNames(
                  "rounded-full border px-4 py-2 text-sm transition",
                  pathname === item.href
                    ? "border-sky-400 bg-sky-400/15 text-sky-300"
                    : "border-white/10 bg-white/5 text-slate-300 hover:bg-white/10"
                )}
              >
                {item.label}
              </Link>
            ))}
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-7xl px-6 py-8">{children}</main>
    </div>
  );
}
