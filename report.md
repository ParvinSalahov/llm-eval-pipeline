# AI Çıxışının Qiymətləndirilməsi və Adaptasiya Hesabatı

## 1. Qiymətləndirmə Metodologiyası
- **Test Dəsti:** 15 sualdan ibarət test dəsti (Normal suallar və Kənar hallar / Edge Cases).
- **LLM-as-a-Judge:** `gpt-4o-mini` modeli vasitəsilə avtomatlaşdırılmış skoring, əsaslandırma və uğursuzluq kateqoriyalarının təyini.

## 2. Metrikalar və Müqayisə (Əvvəl vs Sonra)

| Metrika | Baseline (Əvvəl) | Few-Shot Prompt (Sonra) |
| :--- | :--- | :--- |
| **Pass Rate / Accuracy** | 93.3% | 93.3% |
| **Orta Latency** | 2.07s | 1.74s |
| **Orta Token Xərci** | 151.5 tokens | 238.5 tokens |
| **Uğursuzluq Sayı** | 2 | 2 |

> **Müşahidə:** Few-shot adaptasiyasından sonra cavabın gecikmə müddəti (Latency) **2.07s-dən 1.74s-ə düşərək optimized oldu**. System prompt böyüdüyü üçün token xərci təbii olaraq arttı.

## 3. Kök-Səbəb Analizi (Root-Cause Analysis)
Test zamanı aşkar edilmiş uğursuzluq kateqoriyaları:
1. **Weak Retrieval/Context (ID 8):** Nil və Amazon çaylarının uzunluq mübahisəsi və dəqiq coğrafi faktların modelin daxili biliklərində ziddiyyət yaratması.
2. **Ambiguous Question (ID 14):** Qeyri-müəyyən və riyazi olaraq iki tərəfli yozula bilən məntiq suallarında (1=5 şərti və 5-in qüvvətləri) modelin fərqli interpretasiya verməsi.

## 4. Keyfiyyət Yoxlamaları və Qərəzlilik (LLM-as-a-Judge Bias)
- **Self-Preference Bias:** Judge kimi istifadə olunan LLM öz generasiya etdiyi cavab formalatına daha yüksək bal yazmağa meyllidir.
- **Məhdudiyyətin Aradan Qaldırılması:** Qərəzliliyi azaltmaq üçün Judge modelinə Pydantic şablonu ilə strict JSON strukturu tətbiq olunmuş və cavablar konkret qiymətləndirmə rubrikası ilə skorlanmışdır.