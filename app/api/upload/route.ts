import {NextRequest,NextResponse} from "next/server";

export async function Upload(request:NextRequest){
    try{
        const formData = await request.formData()
        const file = formData.get("file") as File;

        if(!file){
            return NextResponse.json(
                {error:"没有文件"},
                {status:400}
            )
        }
        const openaiApiUrl = process.env.OPENAI_API_URL
        const openaiApiKey = process.env.OPENAI_API_KEY

        const res = await fetch(openaiApiUrl!,{
            method:"POST",
            headers:{
                'Authorization':`Bearer ${openaiApiKey}`,
            },
            body:formData,
        })
        console.log("上传成功")
        return NextResponse.json(
            {success:true,
            status:200}
        )
    }catch(error){
        return NextResponse.json(
            {error:"上传失败"},
            {status:500}
        )
    }

}