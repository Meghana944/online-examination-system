
APTITUDE_DATA = [
    # 1-10: Percentages
    ("What is 20% of 250?", "25|40|50|60", "50", "Easy"),
    ("What is 15% of 200?", "20|25|30|35", "30", "Easy"),
    ("A number increases from 100 to 120. What is the percentage increase?", "10%|15%|20%|25%", "20%", "Easy"),
    ("What is 25% of 400?", "50|75|100|125", "100", "Easy"),
    ("A student scores 80 out of 100. What is the percentage?", "60%|70%|80%|90%", "80%", "Easy"),
    ("What is 10% of 750?", "65|70|75|80", "75", "Easy"),
    ("A number decreases from 200 to 150. Find the percentage decrease.", "20%|25%|30%|35%", "25%", "Easy"),
    ("If 40% of a number is 80, find the number.", "100|150|200|250", "200", "Medium"),
    ("What is 5% of 600?", "20|25|30|35", "30", "Easy"),
    ("A price of ₹500 increases by 10%. What is the new price?", "₹525|₹540|₹550|₹600", "₹550", "Easy"),

    # 11-20: Profit and Loss
    ("A product is bought for ₹100 and sold for ₹120. Find the profit.", "₹10|₹15|₹20|₹25", "₹20", "Easy"),
    ("Cost price is ₹200 and selling price is ₹180. Find the loss.", "₹10|₹20|₹30|₹40", "₹20", "Easy"),
    ("An item costs ₹500 and is sold for ₹600. Find the profit percentage.", "10%|15%|20%|25%", "20%", "Medium"),
    ("An item is bought for ₹400 and sold for ₹300. Find the loss percentage.", "20%|25%|30%|35%", "25%", "Medium"),
    ("If cost price is ₹800 and profit is ₹200, find selling price.", "₹900|₹950|₹1000|₹1100", "₹1000", "Easy"),
    ("A shopkeeper buys an item for ₹250 and sells it for ₹275. Find profit percentage.", "5%|10%|15%|20%", "10%", "Medium"),
    ("An item sold for ₹900 gives a loss of ₹100. Find cost price.", "₹800|₹900|₹1000|₹1100", "₹1000", "Easy"),
    ("A product costs ₹600. It is sold at 15% profit. Find selling price.", "₹660|₹680|₹690|₹700", "₹690", "Medium"),
    ("A shopkeeper sells an item for ₹450 at a loss of 10%. Find cost price.", "₹450|₹475|₹500|₹525", "₹500", "Medium"),
    ("An article is sold for ₹720 at 20% profit. Find cost price.", "₹500|₹550|₹600|₹650", "₹600", "Medium"),

    # 21-30: Average
    ("Find the average of 10, 20, 30.", "15|20|25|30", "20", "Easy"),
    ("Find the average of 5, 10, 15, 20.", "10|12.5|15|17.5", "12.5", "Easy"),
    ("The average of 4 numbers is 20. Find their total.", "60|70|80|90", "80", "Easy"),
    ("The average age of 5 people is 25. Find their total age.", "100|110|125|150", "125", "Easy"),
    ("Find the average of the first five natural numbers.", "2|3|4|5", "3", "Easy"),
    ("The average of 10 and 30 is?", "15|20|25|30", "20", "Easy"),
    ("The average of 6 numbers is 15. If their total is 90, how many numbers are there?", "4|5|6|7", "6", "Easy"),
    ("The average of 3 numbers is 12. Two numbers are 10 and 14. Find the third number.", "10|12|14|16", "12", "Medium"),
    ("Find the average of 12, 18, 24, 30.", "18|20|21|24", "21", "Easy"),
    ("The average of 8 numbers is 10. If one number is 17, what is the average of the remaining 7?", "8|9|10|11", "9", "Medium"),

    # 31-40: Ratio and Proportion
    ("Simplify the ratio 10:20.", "1:2|2:1|1:3|3:2", "1:2", "Easy"),
    ("Divide 100 in the ratio 2:3. What is the first share?", "20|30|40|60", "40", "Easy"),
    ("If A:B = 3:4 and A = 15, find B.", "15|18|20|25", "20", "Medium"),
    ("Find the ratio of 25 to 100.", "1:2|1:3|1:4|2:5", "1:4", "Easy"),
    ("If 4 pens cost ₹20, what is the cost of 8 pens?", "₹30|₹35|₹40|₹45", "₹40", "Easy"),
    ("Two numbers are in the ratio 2:5. Their sum is 35. Find the smaller number.", "5|10|15|20", "10", "Medium"),
    ("If A:B = 5:2 and B = 10, find A.", "20|25|30|35", "25", "Medium"),
    ("The ratio of boys to girls is 3:2. If there are 30 boys, how many girls are there?", "10|15|20|25", "20", "Medium"),
    ("Simplify 18:24.", "2:3|3:4|4:5|5:6", "3:4", "Easy"),
    ("If 6 workers complete a task in 10 days, how many worker-days are needed?", "40|50|60|70", "60", "Medium"),

    # 41-50: Time and Work
    ("A can complete a job in 10 days. What part of the job does A complete in one day?", "1/5|1/10|1/15|1/20", "1/10", "Easy"),
    ("A completes work in 5 days. How much work is completed in 2 days?", "1/5|2/5|3/5|4/5", "2/5", "Easy"),
    ("If 4 workers finish a job in 6 days, how many worker-days are required?", "10|20|24|30", "24", "Easy"),
    ("A can complete a job in 12 days. B can complete it in 6 days. How long will they take together?", "3 days|4 days|5 days|6 days", "4 days", "Medium"),
    ("If 10 people finish work in 5 days, how many days will 5 people take at the same rate?", "5|8|10|15", "10", "Medium"),
    ("A completes work in 8 days. B completes it in 8 days. How long together?", "2 days|4 days|6 days|8 days", "4 days", "Easy"),
    ("If 3 machines produce 300 items in one hour, how many items can 6 machines produce in one hour at the same rate?", "300|450|600|900", "600", "Medium"),
    ("A can finish a task in 20 days. How many days will 2 identical workers take?", "5|10|15|20", "10", "Easy"),
    ("A and B together complete a job in 6 days. How many days will they take to complete 2 identical jobs?", "6|10|12|18", "12", "Medium"),
    ("If 12 workers complete a job in 15 days, how many days will 18 workers take?", "8|10|12|15", "10", "Medium"),

    # 51-60: Speed, Distance and Time
    ("A car travels 100 km in 2 hours. Find its speed.", "40 km/h|50 km/h|60 km/h|70 km/h", "50 km/h", "Easy"),
    ("A train travels at 60 km/h for 3 hours. Find distance.", "120 km|150 km|180 km|200 km", "180 km", "Easy"),
    ("How much time is required to travel 120 km at 40 km/h?", "2 hours|3 hours|4 hours|5 hours", "3 hours", "Easy"),
    ("Convert 72 km/h into m/s.", "10|15|20|25", "20", "Medium"),
    ("A person walks 5 km in one hour. How far will they walk in 4 hours?", "10 km|15 km|20 km|25 km", "20 km", "Easy"),
    ("A bike covers 150 km in 3 hours. Find average speed.", "40 km/h|45 km/h|50 km/h|60 km/h", "50 km/h", "Easy"),
    ("A vehicle travels at 80 km/h. How far will it travel in 30 minutes?", "20 km|30 km|40 km|50 km", "40 km", "Medium"),
    ("A train travels 240 km at 60 km/h. Find time.", "2 hours|3 hours|4 hours|5 hours", "4 hours", "Easy"),
    ("Convert 36 km/h into m/s.", "5|10|15|20", "10", "Medium"),
    ("A car travels 90 km in 1.5 hours. Find speed.", "40 km/h|50 km/h|60 km/h|70 km/h", "60 km/h", "Medium"),

    # 61-70: Simple Interest
    ("Find simple interest on ₹1000 at 10% for 1 year.", "₹50|₹100|₹150|₹200", "₹100", "Easy"),
    ("Find simple interest on ₹2000 at 5% for 2 years.", "₹100|₹150|₹200|₹250", "₹200", "Easy"),
    ("What is the formula for simple interest?", "P×R×T/100|P+R+T|P×R|P/T", "P×R×T/100", "Easy"),
    ("Find the simple interest on ₹5000 at 10% for 2 years.", "₹500|₹750|₹1000|₹1500", "₹1000", "Easy"),
    ("If principal is ₹1000 and interest is ₹100, find the total amount.", "₹1000|₹1050|₹1100|₹1200", "₹1100", "Easy"),
    ("Find the interest rate if ₹1000 earns ₹100 in one year as simple interest.", "5%|10%|15%|20%", "10%", "Medium"),
    ("Find simple interest on ₹3000 at 4% for 2 years.", "₹120|₹180|₹240|₹300", "₹240", "Easy"),
    ("If simple interest is ₹200, principal is ₹1000 and time is 2 years, find rate.", "5%|10%|15%|20%", "10%", "Medium"),
    ("Find the amount on ₹2000 at 5% simple interest for 1 year.", "₹2050|₹2100|₹2150|₹2200", "₹2100", "Easy"),
    ("Find simple interest on ₹4000 at 5% for 3 years.", "₹400|₹500|₹600|₹700", "₹600", "Medium"),

    # 71-80: Compound Interest
    ("What does compound interest mean?", "Interest only on principal|Interest on principal and accumulated interest|No interest|Fixed discount", "Interest on principal and accumulated interest", "Easy"),
    ("Find compound interest on ₹1000 at 10% for 1 year.", "₹50|₹100|₹150|₹200", "₹100", "Easy"),
    ("Find the amount on ₹1000 at 10% compounded annually for 2 years.", "₹1100|₹1200|₹1210|₹1220", "₹1210", "Medium"),
    ("What is the compound interest formula for annual compounding?", "P(1+R/100)^T|P×R×T/100|P+R+T|P/T", "P(1+R/100)^T", "Medium"),
    ("Find compound interest on ₹2000 at 10% for 1 year.", "₹100|₹150|₹200|₹250", "₹200", "Easy"),
    ("For the same positive rate and time greater than one year, compound interest is generally:", "Less than simple interest|Equal to simple interest|Greater than simple interest|Always zero", "Greater than simple interest", "Medium"),
    ("Find the amount on ₹2000 at 5% compounded annually for 1 year.", "₹2050|₹2100|₹2150|₹2200", "₹2100", "Easy"),
    ("Find compound interest on ₹1000 at 20% for 2 years.", "₹400|₹420|₹440|₹450", "₹440", "Medium"),
    ("If ₹1000 becomes ₹1100 after one year compounded annually, find the annual rate.", "5%|10%|15%|20%", "10%", "Easy"),
    ("Find the amount on ₹1000 at 10% compounded annually for 3 years.", "₹1300|₹1310|₹1331|₹1350", "₹1331", "Medium"),

    # 81-90: Number System
    ("What is the smallest prime number?", "0|1|2|3", "2", "Easy"),
    ("Which of the following is a prime number?", "9|15|17|21", "17", "Easy"),
    ("What is the LCM of 4 and 6?", "6|8|12|24", "12", "Easy"),
    ("What is the HCF of 12 and 18?", "3|4|6|9", "6", "Easy"),
    ("Which number is divisible by 3?", "124|125|126|128", "126", "Easy"),
    ("What is the square of 15?", "200|215|225|250", "225", "Easy"),
    ("What is the cube of 3?", "9|18|27|36", "27", "Easy"),
    ("What is the smallest composite number?", "1|2|3|4", "4", "Easy"),
    ("Which of these is an even prime number?", "2|4|6|8", "2", "Easy"),
    ("What is the remainder when 17 is divided by 5?", "1|2|3|4", "2", "Easy"),

    # 91-100: Probability and Permutations
    ("What is the probability of getting heads when tossing a fair coin?", "1/4|1/2|3/4|1", "1/2", "Easy"),
    ("What is the probability of rolling a 6 on a fair six-sided die?", "1/2|1/3|1/6|1/4", "1/6", "Easy"),
    ("How many outcomes are possible when tossing two coins?", "2|3|4|6", "4", "Easy"),
    ("What is the probability of getting an even number on a fair die?", "1/6|1/3|1/2|2/3", "1/2", "Easy"),
    ("How many ways can 2 different books be arranged?", "1|2|3|4", "2", "Easy"),
    ("How many ways can 3 different objects be arranged?", "3|6|9|12", "6", "Medium"),
    ("A bag contains 3 red balls and 2 blue balls. What is the probability of picking a red ball?", "1/5|2/5|3/5|4/5", "3/5", "Easy"),
    ("What is the probability of getting a number greater than 4 on a fair die?", "1/6|1/3|1/2|2/3", "1/3", "Easy"),
    ("How many outcomes are possible when tossing 3 coins?", "4|6|8|9", "8", "Medium"),
    ("A card is selected from 4 cards numbered 1 to 4. What is the probability of selecting number 2?", "1/2|1/3|1/4|1", "1/4", "Easy")
]


def get_aptitude_questions():
    questions = []

    for question, options, answer, difficulty in APTITUDE_DATA:
        questions.append({
            "question": question,
            "options": options.split("|"),
            "answer": answer,
            "difficulty": difficulty
        })

    return questions


if __name__ == "__main__":
    print("Aptitude questions:", len(get_aptitude_questions()))
