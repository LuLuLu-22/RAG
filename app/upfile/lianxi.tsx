import { NextRequest,NextResponse } from "next/server";

export async function POST(request:NextRequest){
    try{
        const formData = await request.formData();
        const file = formData.get("file") as File;

        if(!file){
            return NextResponse.json(
                {error:"没有查询到文件"},
                {status:400}
            );
        }
        const openaiApiUrl = process.env.OPENAI_API_URL;
        const openaiApiKey = process.env.OPENAI_API_KEY;
        const response = await fetch(openaiApiUrl!,{
            method:"POST",
            headers:{
                'Authorization':`Bearer ${openaiApiKey}`,
            },
            body:formData
        });
        console.log(`成功接收文件${file.name}`)
        return NextResponse.json({
            success:true,
            message:"文件上传成功"
        });
    }catch(error){
        console.error("文件上传失败",error);
        return NextResponse.json({
            success:false,
            message:"文件上传失败"
        },{status:500})
    }
}



'use client'                                                              //用户端

import React, { useState } from "react"                                   //导入useState

export default function UploadPage(){                                     //导出一个组件
    const [file, setFile] = useState<File | null>(null)                   //设置file状态
    const [message, setMessage] = useState('')                            //设置message状态


    const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) =>{   //设置handleFileChange函数
        if (e.target.files && e.target.files.length > 0){                   //检查用户是否选中了文件
            setFile(e.target.files[0])                                      //将选中的的第一个文件保存到file状态中
        }
    };

    const handleUpload = async () => {
        if(!file) {                                                         //如果file状态为空（用户没选文件）
            setMessage('请先选择文件')                                          
            return;                                                         //终止函数执行
        }

        const formData = new FormData();                                    //创建一个FormData对象
        formData.append("file", file);                                      //将文件添加到FormData对象中

        try{                                                                //尝试执行以下代码，防崩溃
            const res = await fetch('/api/upload',{                         //发送一个POST请求到/api/upload
                method:'POST',                                              //设置请求方法为POST
                body:formData,                                              //将FormData对象作为请求体
            })
            if(res.ok){                                                     //如果成功返回
                setMessage('上传成功')                                      //设置message状态为上传成功
            }else{                                                          //如果失败返回
                setMessage('上传失败')                                      //设置message状态为上传失败
            }
        }catch(error){                                                      //如果发生错误
            console.error(error)                                            //在控制台打印错误
            setMessage('上传失败')                                          //设置message状态为上传失败
        }
    }

    return(                                                                //返回一个div
        <div>
            <input type="file" onChange={handleFileChange}/>
            <button onClick={handleUpload}>上传</button>
            {message && <p>{message}</p>}
        </div>
    )
}