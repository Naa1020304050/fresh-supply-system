# FreshSupply Core

نظام لإدارة دفعات المنتجات الطازجة باستخدام FastAPI وSQLite. وثيقة المتطلبات ومخطط الاستخدام في [SRS](docs/SRS.pdf) و[تسلسل إنشاء شحنة](docs/Sequence.pdf).

## التشغيل في GitHub Codespaces

من جذر المشروع شغّل الأوامر التالية في Bash باستخدام Python 3.12. اختر مفتاحًا عشوائيًا قويًا واحتفظ به خارج المستودع.

```bash
python -m pip install -r requirements.txt
python -m pytest -q
read -rsp "Admin registration key: " FRESH_ADMIN_KEY
export FRESH_ADMIN_KEY
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

افتح المنفذ 8000 من Ports وأضف `/docs` للرابط. اترك المنفذ خاصًا واستخدم HTTPS. أوقف Codespace بعد التجربة.

## تجربة من Swagger

1. اختر Try it out في POST /api/auth/register. أدخل المفتاح في x-admin-key واسمًا إنجليزيًا مثل manager وكلمة مرور خاصة من 8 أحرف على الأقل. ترك المفتاح فارغًا ينشئ حساب مشاهدة فقط.
2. اضغط Authorize وأدخل اسم المستخدم وكلمة المرور. تحقق من دورك في GET /api/auth/me.
3. أرسل الدفعة التالية إلى POST /api/inventory/products واحفظ رقم id.

```json
{"sku":"B1","name":"Milk","category":"Dairy","quantity":10,"max_temperature":4,"expiry_date":"2099-01-01T00:00:00Z"}
```

4. في عملية audit أدخل رقم الدفعة ودرجة 4. تظهر NORMAL لأن التنبيه يحدث فقط فوق الحد.
5. أنشئ شحنة عبر POST /api/shipments. استبدل 1 برقم الدفعة الفعلي.

```json
{"product_id":1,"quantity":6,"destination":"Riyadh"}
```

6. تتبّع الشحنة برقمها من GET /api/shipments/{shipment_id} ثم نفّذ deliver. المتبقي 4 وحدات.
7. افحص الدفعة بدرجة 5 ثم افتح GET /api/inventory/spoilage. يجمع التقرير تلقائيًا الدفعات المنتهية أو التي تجاوزت الحرارة وقت طلب التقرير. يظل الحجز قائمًا للمراجعة حتى بعد قراءة طبيعية. لا توجد عملية لفك الحجز في هذا الإصدار.

## للمناقشة

- يتحقق Pydantic من المدخلات قبل تنفيذ الطلب. يحدد الراوتر الصلاحية وتنفذ الخدمة قواعد العمل ويحفظ SQLAlchemy البيانات.
- خصم الكمية مشروط بتوفر المخزون وسلامة الدفعة ويتم مع إنشاء الشحنة في معاملة واحدة. أي فشل قبل الاعتماد يمنع الخصم الجزئي.
- تستخدم الاختبارات قاعدة مؤقتة في الذاكرة حتى لا تتغير بيانات التشغيل. جرّب كمية سالبة لمشاهدة 422 أو رمزًا مكررًا لمشاهدة 400.

## رفع المشروع مع السجل

فك الضغط وافتح الطرفية داخل المجلد الذي يحتوي على main.py. أنشئ مستودع GitHub فارغًا باسم fresh-supply-system دون README، ثم استبدل USERNAME باسم حسابك ونفذ الأوامر بعد مراجعة الملفات.

```bash
git log --oneline
git remote add origin https://github.com/USERNAME/fresh-supply-system.git
git push -u origin main
```

رفع الملفات يدويًا من المتصفح لا ينقل سجل Git. راجع متطلبات المقرر قبل النشر.
