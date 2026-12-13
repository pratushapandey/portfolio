
// Edit the answers here. Each entry: [keywords, answer]
const QA=[
 [['hello','hi','hey'],"Hello! Ask me about Pratusha's experience, projects, skills, education or how to contact her."],
 [['who','about','yourself','introduce','pratusha','intro'],"Pratusha Pandey is an AI/ML Software Engineer at Tata Consultancy Services, building computer vision, NLP, RAG and multi-agent solutions on AWS for US clients."],
 [['experience','work','job','tcs','company','role'],"She has worked at TCS, Delhi since April 2025 on three projects: Document Intelligence, a Text Classification Engine and Multi-Agent Knowledge Discovery."],
 [['project','projects','built'],"TCS: Document Intelligence, Text Classification, Knowledge Discovery. Personal: Paper Trail (in progress) and Sentinel Ops (design stage)."],
 [['document','ocr','vision','validation','barcode'],"Document Intelligence: OpenCV, Tesseract and Playwright. Extraction accuracy up 20-25%, execution time down 60%, manual effort down 70%."],
 [['nlp','bert','classification','text'],"Text Classification Engine: BERT and Hugging Face pipelines with 90%+ accuracy and 15-20% better reliability."],
 [['rag','agent','agents','knowledge','langchain','bedrock','generative'],"Multi-Agent Knowledge Discovery: RAG with LangChain, FAISS, AWS Bedrock and Amazon Titan, plus agents with memory and tool calling."],
 [['paper','trail','personal','side'],"Paper Trail is a personal RAG assistant with page-level citations. It is in progress."],
 [['sentinel','incident','ops'],"Sentinel Ops is a personal multi-agent incident triage system. It is at the design stage, not built yet."],
 [['skill','skills','stack','technology','python','language','languages','aws'],"Python, PySpark, SQL, C++; PyTorch, TensorFlow, Hugging Face, LangChain; AWS Bedrock, S3, DynamoDB, FAISS, MySQL."],
 [['education','college','degree','study','cgpa','university','btech'],"B.Tech in Computer Science and Engineering, Maulana Abul Kalam Azad University of Technology, 2020-2024, CGPA 9.10/10."],
 [['certification','certifications','certificate','course'],"Certifications cover Generative AI and LLMs, LangChain, Prompt Engineering, Agentic AI, Machine Learning and AWS Bedrock."],
 [['contact','email','reach','hire','linkedin','connect'],"Email pratushapandey08@gmail.com or find her at linkedin.com/in/pratusha-pandey."]];
const reply=q=>{const w=q.toLowerCase().match(/[a-z]+/g)||[];let best=0,ans="I only know about Pratusha's portfolio. Try asking about projects, skills, education or contact.";
 QA.forEach(([k,a],i)=>{const s=k.filter(x=>w.includes(x)).length*(i>3?3:i?2:1);if(s>best){best=s;ans=a}});return ans};
document.body.insertAdjacentHTML('beforeend',`<button id="bot-btn" class="btn">Ask me</button><div id="bot" hidden><div id="log"></div><div id="chips"></div><form id="ask"><input aria-label="Your question" placeholder="Ask about my work"><button>Send</button></form></div>`);
const $=s=>document.querySelector(s);
const say=(t,me)=>{const d=document.createElement('div');d.textContent=t;if(me)d.className='me';$('#log').append(d);$('#log').scrollTop=1e6};
const ask=q=>{say(q,1);say(reply(q))};
say("Hi! I'm the portfolio assistant. What would you like to know?");
['Projects','Skills','Experience','Education','Contact'].forEach(t=>{const b=document.createElement('button');b.textContent=t;b.onclick=()=>ask(t);$('#chips').append(b)});
$('#bot-btn').onclick=()=>{$('#bot').hidden=!$('#bot').hidden};
$('#ask').onsubmit=e=>{e.preventDefault();const i=$('#ask input');if(i.value.trim())ask(i.value.trim());i.value=''};
