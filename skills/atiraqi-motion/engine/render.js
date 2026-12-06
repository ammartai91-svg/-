const {chromium}=require('playwright');const {spawn}=require('child_process');
const SRC=process.argv[2],OUT=process.argv[3],FRAMES=+process.argv[4]||568;
(async()=>{
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+process.cwd()+'/page.html');await p.evaluate(()=>document.fonts.ready);
 await p.evaluate(()=>Promise.all([300,800].map(w=>document.fonts.load(w+' 40px C','أني ؟ 123'))));
 const ff=spawn('ffmpeg',['-y','-v','error','-i',SRC,'-f','image2pipe','-framerate','30','-c:v','png','-i','-','-filter_complex','[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]','-map','[v]','-map','0:a','-c:v','libx264','-crf','18','-preset','medium','-c:a','aac','-b:a','192k','-shortest',OUT],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<FRAMES;i++){await p.evaluate(t=>setT(t),i/30);const buf=await p.screenshot({omitBackground:true,type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done');
})();
