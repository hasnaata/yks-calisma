---
baslik: Bağımlı ve Bağımsız Olayların Olasılıkları · Alıştırma
ders: ayt-matematik
soru: 12
guncelleme: 2026-12-12
---
# Alıştırma: Bağımlı ve Bağımsız Olayların Olasılıkları

Sorular özgündür ve ÖSYM soru tarzında yazılmıştır. Derse bakmadan çöz.

## Isınma

### Soru 1 · Kolay
$A$ ve $B$ bağımsız iki olaydır. $P(A) = \frac{1}{3}$ ve $P(B) = \frac{3}{5}$ olduğuna göre $P(A \cap B)$ kaçtır?

A) $\frac{2}{15}$
B) $\frac{1}{5}$
C) $\frac{4}{15}$
D) $\frac{5}{9}$
E) $\frac{14}{15}$

**Cevap:** B
**Çözüm:** Bağımsız olaylarda $P(A \cap B) = P(A) \cdot P(B) = \frac{1}{3} \cdot \frac{3}{5} = \frac{1}{5}$. Olasılıkları toplayan $\frac{14}{15}$, birini diğerine bölen $\frac{5}{9}$ bulur.

### Soru 2 · Kolay
Bir madenî para ve bir zar birlikte atılıyor.

Paranın tura gelmesi veya zarın 4'ten büyük gelmesi olasılığı kaçtır?

A) $\frac{1}{6}$
B) $\frac{1}{3}$
C) $\frac{1}{2}$
D) $\frac{2}{3}$
E) $\frac{5}{6}$

**Cevap:** D
**Çözüm:** $P(T) = \frac{1}{2}$, $P(Z > 4) = \frac{2}{6} = \frac{1}{3}$; bağımsızdır. En az biri: $\frac{1}{2} + \frac{1}{3} - \frac{1}{2} \cdot \frac{1}{3} = \frac{2}{3}$. Kesişimi çıkarmayan $\frac{5}{6}$, yalnız birini hesaplayan $\frac{1}{2}$, ikisini birden hesaplayan $\frac{1}{6}$ bulur.

### Soru 3 · Kolay
Bir torbada renkleri dışında özdeş 3 kırmızı ve 2 beyaz top vardır. Torbadan geri atılmamak üzere art arda iki top çekiliyor.

Çekilen iki topun da kırmızı olma olasılığı kaçtır?

A) $\frac{3}{10}$
B) $\frac{9}{25}$
C) $\frac{2}{5}$
D) $\frac{1}{2}$
E) $\frac{3}{5}$

**Cevap:** A
**Çözüm:** Birinci kırmızı: $\frac{3}{5}$. Geriye 2 kırmızı, 2 beyaz kalır; ikinci kırmızı: $\frac{2}{4}$. Çarpım $\frac{3}{5} \cdot \frac{2}{4} = \frac{3}{10}$. Topu geri atılmış gibi hesaplayan $\frac{9}{25}$ bulur.

## Orta

### Soru 4 · Orta
$A$ ve $B$ bağımsız iki olaydır. $P(A) = 0{,}6$ ve $P(A \cup B) = 0{,}8$ olduğuna göre $P(B)$ kaçtır?

A) $0{,}2$
B) $0{,}25$
C) $0{,}3$
D) $0{,}4$
E) $0{,}5$

**Cevap:** E
**Çözüm:** $P(B) = p$ olsun. $0{,}8 = 0{,}6 + p - 0{,}6p$, yani $0{,}2 = 0{,}4p$ ve $p = 0{,}5$. Kontrol: $0{,}6 + 0{,}5 - 0{,}3 = 0{,}8$. Olayları ayrık sanıp $0{,}8 - 0{,}6$ yapan $0{,}2$ bulur.

### Soru 5 · Orta
Üç oyuncu bir hedefe birbirinden bağımsız birer atış yapıyor. Hedefi vurma olasılıkları sırasıyla $\frac{1}{2}$, $\frac{1}{3}$ ve $\frac{1}{4}$'tür.

Hedefin yalnızca bir oyuncu tarafından vurulma olasılığı kaçtır?

A) $\frac{1}{24}$
B) $\frac{1}{4}$
C) $\frac{11}{24}$
D) $\frac{3}{4}$
E) $\frac{23}{24}$

**Cevap:** C
**Çözüm:** Yalnız birinci: $\frac{1}{2} \cdot \frac{2}{3} \cdot \frac{3}{4} = \frac{6}{24}$; yalnız ikinci: $\frac{1}{2} \cdot \frac{1}{3} \cdot \frac{3}{4} = \frac{3}{24}$; yalnız üçüncü: $\frac{1}{2} \cdot \frac{2}{3} \cdot \frac{1}{4} = \frac{2}{24}$. Toplam $\frac{11}{24}$. $\frac{1}{24}$ üçünün de vurma, $\frac{1}{4}$ hiçbirinin vuramama, $\frac{3}{4}$ en az bir oyuncunun vurma olasılığıdır.

### Soru 6 · Orta
Bir zar bir kez atılıyor. $A = \{1, 2\}$ olayı veriliyor.

$B$ olayı aşağıdakilerden hangisi olursa $A$ ile $B$ bağımsız olur?

A) $\{1, 3, 5\}$
B) $\{1, 2, 3\}$
C) $\{3, 4, 5, 6\}$
D) $\{2, 4\}$
E) $\{1, 2, 3, 4\}$

**Cevap:** A
**Çözüm:** $P(A) = \frac{1}{3}$. A'da $A \cap B = \{1\}$: $\frac{1}{6} = \frac{1}{3} \cdot \frac{3}{6}$, bağımsız. B'de $\frac{2}{6} \ne \frac{1}{6}$; C'de olaylar ayrık ($0 \ne \frac{2}{9}$); D'de $\frac{1}{6} \ne \frac{1}{9}$; E'de $\frac{2}{6} \ne \frac{2}{9}$.

### Soru 7 · Orta
Bir kutudaki 8 ampulün 3'ü bozuktur. Kutudan rastgele 3 ampul aynı anda alınıyor.

Alınan ampullerden tam olarak birinin bozuk olma olasılığı kaçtır?

A) $\frac{5}{28}$
B) $\frac{3}{8}$
C) $\frac{225}{512}$
D) $\frac{15}{28}$
E) $\frac{23}{28}$

**Cevap:** D
**Çözüm:** Tüm seçimler $C(8, 3) = 56$. 1 bozuk ve 2 sağlam: $C(3, 1) \cdot C(5, 2) = 3 \cdot 10 = 30$. Olasılık $\frac{30}{56} = \frac{15}{28}$. $\frac{5}{28}$ hiç bozuk olmamasının, $\frac{23}{28}$ en az bir bozuk olmasının olasılığıdır; $\frac{225}{512}$ ampulleri geri koyarak (iadeli) hesaplamaktır.

## ÖSYM tarzı

### Soru 8 · ÖSYM tarzı
Bir ofisteki iki fotokopi makinesi birbirinden bağımsız çalışmaktadır. Bir gün içinde birinci makinenin arızalanma olasılığı $0{,}1$, ikincininki $0{,}2$'dir.

İki makine de çalışırsa işler normal yürür, yalnız bir makine çalışırsa işler yavaşlar, ikisi de arızalanırsa işler durur.

Buna göre bir günde işlerin **yavaşlama** olasılığı kaçtır?

A) $0{,}02$
B) $0{,}26$
C) $0{,}30$
D) $0{,}72$
E) $0{,}98$

**Cevap:** B
**Çözüm:** Yalnız bir makinenin çalışması: birinci çalışır ikinci arızalı $0{,}9 \cdot 0{,}2 = 0{,}18$, birinci arızalı ikinci çalışır $0{,}1 \cdot 0{,}8 = 0{,}08$. Toplam $0{,}26$. $0{,}72$ normal yürüme, $0{,}02$ durma olasılığıdır; $0{,}30$ arıza olasılıklarını toplamaktır.

### Soru 9 · ÖSYM tarzı
Bir okuldaki öğrencilerin gözlük kullanma ve düzenli spor yapma durumları aşağıdaki tabloda verilmiştir. Tablodaki bir sayı $x$ ile gösterilmiştir.

| | Spor yapan | Spor yapmayan |
|---|---|---|
| Gözlüklü | $x$ | 20 |
| Gözlüksüz | 90 | 60 |

Bu okuldan rastgele seçilen bir öğrencinin gözlüklü olması olayı ile spor yapan olması olayı bağımsızdır.

Buna göre $x$ kaçtır?

A) 10
B) 15
C) 20
D) 25
E) 30

**Cevap:** E
**Çözüm:** Bağımsızlıkta spor yapma oranı gözlüklülerde ve gözlüksüzlerde aynı olmalıdır: $\frac{x}{x + 20} = \frac{90}{150}$, buradan $150x = 90x + 1800$, $x = 30$. Kontrol: toplam 200; $P(G) = \frac{50}{200}$, $P(S) = \frac{120}{200}$, $P(G \cap S) = \frac{30}{200} = \frac{1}{4} \cdot \frac{3}{5}$.

### Soru 10 · ÖSYM tarzı
6 kız ve 4 erkek öğrencinin bulunduğu bir kulüpte kura ile önce bir başkan, ardından kalan öğrenciler arasından bir başkan yardımcısı seçilecektir.

Başkanın kız, başkan yardımcısının erkek olma olasılığı kaçtır?

A) $\frac{2}{15}$
B) $\frac{6}{25}$
C) $\frac{4}{15}$
D) $\frac{8}{15}$
E) $\frac{3}{5}$

**Cevap:** C
**Çözüm:** Başkanın kız olması $\frac{6}{10}$; geriye 5 kız, 4 erkek kalır, yardımcının erkek olması $\frac{4}{9}$. Çarpım $\frac{24}{90} = \frac{4}{15}$. Aynı kişinin tekrar seçilebileceğini düşünen $\frac{6}{10} \cdot \frac{4}{10} = \frac{6}{25}$, sırayı önemsemeyip iki yolu toplayan $\frac{8}{15}$ bulur; $\frac{2}{15}$ ikisinin de erkek olmasıdır.

### Soru 11 · ÖSYM tarzı
Bir zar iki kez atılıyor. Aşağıdaki olaylar tanımlanıyor:

- $A$: birinci atışta 6 gelmesi
- $B$: iki atışın toplamının 7 olması
- $C$: iki atışın toplamının 12 olması

Buna göre

I. $A$ ile $B$ bağımsız olaylardır.
II. $A$ ile $C$ bağımsız olaylardır.
III. $B$ ile $C$ ayrık olaylardır.

ifadelerinden hangileri doğrudur?

A) Yalnız I
B) Yalnız III
C) I ve II
D) I ve III
E) II ve III

**Cevap:** D
**Çözüm:** $P(A) = \frac{1}{6}$, $P(B) = \frac{6}{36} = \frac{1}{6}$, $P(C) = \frac{1}{36}$. I: $A \cap B = \{(6, 1)\}$, $\frac{1}{36} = \frac{1}{6} \cdot \frac{1}{6}$; doğru. II: $A \cap C = \{(6, 6)\}$, $\frac{1}{36} \ne \frac{1}{6} \cdot \frac{1}{36}$; yanlış. III: toplam aynı anda 7 ve 12 olamaz; doğru.

### Soru 12 · ÖSYM tarzı
Bir kavanozda yalnızca 3 çilekli ve $n$ tane naneli şeker vardır. Kavanozdan rastgele aynı anda iki şeker alındığında ikisinin de çilekli olma olasılığı $\frac{1}{12}$'dir.

Buna göre $n$ kaçtır?

A) 6
B) 7
C) 8
D) 9
E) 10

**Cevap:** A
**Çözüm:** $\frac{C(3, 2)}{C(n + 3, 2)} = \frac{3}{\frac{(n + 3)(n + 2)}{2}} = \frac{6}{(n + 3)(n + 2)} = \frac{1}{12}$. Buradan $(n + 3)(n + 2) = 72 = 9 \cdot 8$, $n = 6$. Kontrol: 9 şekerden 2'si $36$ yolla, 2 çilekli $3$ yolla seçilir; $\frac{3}{36} = \frac{1}{12}$.
