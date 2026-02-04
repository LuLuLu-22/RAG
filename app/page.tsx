"use client";

import { useEffect, useState } from "react";

export default function Page() {
  const[text,setText]=useState("")
  const[list,setList]=useState<string[]>([])
  
  useEffect(()=> {
    setList(["张三","李四"]);
  },[])

  return(
    <div className="flex flex-col min-h-screen bg-gray-200 ">
      <div className="flex flex-col min-h-screen bg-white rounded-lg shadow-lg p-8 gap-6">
        <h3 className="flex justify-center text-xl text-black font-bold">输入笔记</h3>
        <div className="flex gap-2">
          <input
          value={text} 
          onChange={(e) =>setText(e.target.value)} className="w-full flex-1 border rounded-lg shadow-lg p-2 placeholder-gray-300 focus:outline-none focus:ring-2 focus:ring-purple-500 text-black"
          type="text"
          placeholder="请输入笔记"
          />
          <button
          className="flex p-2 rounded-lg shadow-lg bg-purple-400 cursor-pointer hover:bg-purple-600"
          onClick={() =>{
            if (text.trim() === ""){
              return;
            }
            setList(prev => [...prev,text])
            setText("");
          }}
          >按钮</button>
        </div>
        <div className="flex flex-col flex-wrap gap-2 text-black">
          <h3 className="text-sm text-gray-500">当前笔记：</h3>
          {list.map((text) => (
            <span
              key={text}
              className="group flex flex-1 px-2 py-2 bg-white justify-between items-center rounded-lg hover:bg-gray-300"
            >
              {text}
              <button  onClick={() => {
                setList((prev) =>
                  prev.filter((item) => item !== text)
                );
              }} className="flex justify-end items-end rounded-lg hover:shadow-sm p-1 text-sm cursor-pointer opacity-0 group-hover:opacity-100 hover:bg-red-400">删除</button>
            </span>
          ))}
        </div>
      </div>
    </div>
  )
}
