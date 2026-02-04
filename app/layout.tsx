// ✅ 修改后的代码
// import { Geist, Geist_Mono } from "next/font/google";  <-- 删掉或注释掉这一行
import "./globals.css";

// const geistSans = ...  <-- 删掉或注释掉这段
// const geistMono = ...  <-- 删掉或注释掉这段

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      {/* 删掉 className 中的变量引用，只保留 antialiased 或者干脆留空 */}
      <body className="antialiased">
        {children}
      </body>
    </html>
  );
}