LLM Evaluation & Few-Shot Adaptation Pipeline

Bu layihə DevJoint təcrübə proqramının **Week 4** tapşırığı çərçivəsində hazırlanmışdır. Layihə LLM çıxışlarının avtomatlaşdırılmış qiymətləndirilməsini (LLM-as-a-Judge), metrikaların izlənilməsini və Few-Shot prompt adaptasiyasının effektivliyini ölçür.

## 🚀 Xüsusiyyətlər

- **Test Dəsti:** Normal və Edge Case suallardan ibarət dataset (`dataset.json`).
- **Avtomatlaşdırılmış Qiymətləndirmə:** `gpt-4o-mini` modeli vasitəsilə JSON formatında LLM-as-a-Judge skoringi və Kök-Səbəb analizi.
- **Metrika İzləmə:** Accuracy / Pass Rate, orta Latency (cavab müddəti) və orta Token xərcinin hesablanması.
- **A/B Test və Adaptasiya:** Baseline vs Few-Shot prompt nəticələrinin müqayisəsi.

## 📁 Qovluq Strukturu

```text
llm_eval_pipeline/
├── .env                  # API açarı (Git-ə yüklənmir)
├── .gitignore            # İstisna fayllar
├── dataset.json          # 15 ədəd test sual-cavab cütlüyü
├── pipeline.py           # Əsas Python qiymətləndirmə skripti
├── report.md             # Qiymətləndirmə və nəticə hesabatı
└── README.md             # Layihə haqqında sənədləşdirmə
🛠️ Quraşdırma və İşə SalınmaRepozitoriyanı klonlayın və qovluğa keçin:Bashgit clone [https://github.com/istifadəçi_adınız/llm-eval-pipeline.git](https://github.com/istifadəçi_adınız/llm-eval-pipeline.git)
cd llm-eval-pipeline
Virtual mühiti yaradın və aktivləşdirin:Bashpython -m venv venv
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
Lazımi paketləri yükləyin:Bashpip install openai pydantic python-dotenv
Kök qovluqda .env faylı yaradın və OpenRouter API açarınızı əlavə edin:Code snippetOPENROUTER_API_KEY=your_api_key_here
Pipeline-ı işə salın:Bashpython pipeline.py
📊 Nəticələrin XülasəsiMetrikaBaseline (Əvvəl)Few-Shot Prompt (Sonra)Pass Rate / Accuracy93.3%93.3%Orta Latency2.07s1.74sOrta Token Xərci151.5 tokens238.5 tokens