'use client'

import {useState} from 'react'

export default function Upload(){
    const [file,setFile] = useState<File | null>(null)
    const [message,setMessage] = useState('')

    const handleFileChange = (e:React.ChangeEvent<HTMLInputElement>)=>{
        if(e.target.files && e.target.files.length > 0){
            setFile(e.target.files[0])
        }
    }
    const handleUpload = async () =>{
        if(!file){
            setMessage("请先选择文件")
            return;
        }
        const formData = new FormData();
        formData.append('file',file)
        try{
            const res = await fetch('/api/upload',{
                method:"POST",
                body:formData
            });
            if(res.ok){
                setMessage('上传成功')
            }else{
                setMessage('上传失败')
            }
        }catch(error){
            console.error(error)
            setMessage('上传失败')
            }
        }
        return(
            <div>
                <input type="file" onChange={handleFileChange}/>
                <button onClick={handleUpload}>上传</button>
                {message && <p>{message}</p>}
            </div>
            )
        }
