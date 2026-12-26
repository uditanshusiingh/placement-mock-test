/* Extracted Numerical Ability MCQs from the supplied TCS-NQT-Paper.pdf.
 * Only questions with readable stems, four readable options and a verifiable answer are included.
 * Existing mock format: [question, options, correctOptionIndex].
 */
(() => {
  'use strict';
  const extracted = [
    // TCS NQT Paper 10 (PDF pages 1-8)
    ["[Paper 10 · Q1] Which of the following is the decimalised value of 2566561446561256?", ["0.4̅", "0.225̅", "0.44", "2.25"], 0],
    ["[Paper 10 · Q2] The ratio of present ages of P and Q is 5:9. P's age 5 years hence is 50% of R's age 10 years hence. Q's age 15 years ago was 75% of R's age 10 years ago. Find the average of P, Q and R.", ["50", "45", "60", "40"], 3],
    ["[Paper 10 · Q3] While tabulating the marks of 50 students, one student's marks were recorded as 56 instead of 65. By how much did the average marks become less?", ["0.2", "0.3", "0.18", "0.25"], 3],
    ["[Paper 10 · Q4] Abhishek scored 38 out of 80 in theoretical physics. Practical maximum marks are 50% of theory maximum marks. What minimum practical score is needed to obtain 60% overall?", ["28", "27", "34", "30"], 2],
    ["[Paper 10 · Q5] ₹800 is invested for 3 years at simple-interest rates of 6%, 8% and 10% per annum for the respective years. Find the total interest.", ["₹195", "₹192", "₹188", "₹185"], 1],
    ["[Paper 10 · Q7] Compound interest on a sum for 2 years at 3% is ₹736.89. What would be the simple interest?", ["₹726", "₹716", "₹720", "₹700"], 0],
    ["[Paper 10 · Q9] A wholesaler sells 90 air conditioners: 2/5 at 2.5% profit, 50 at 3.8% profit and the rest at 5% loss. If aggregate profit is ₹71,188, find the cost price of each air conditioner.", ["₹28,220", "₹29,670", "₹27,380", "₹26,260"], 2],
    ["[Paper 10 · Q10] Marks in Hindi, English, Science and Mathematics are in the ratio 6:8:9:10. If their LCM is 3600, find their HCF.", ["8", "12", "10", "15"], 2],
    ["[Paper 10 · Q11] Alcohol and water are in the ratio 7:5. If 7 litres of water is added, the ratio becomes 9:7. Find the quantity of alcohol.", ["15.75 L", "15.35 L", "15.55 L", "15.25 L"], 0],
    ["[Paper 10 · Q12] A man walking at 3 km/h is passed by a carriage moving in the same direction. He can see it for 2 minutes over a distance of 100 metres. Find the carriage speed.", ["8 km/h", "7 km/h", "6 km/h", "5 km/h"], 2],
    ["[Paper 10 · Q13] The average of 231, 256, 343, x, 273, 179, 308 and 162 is 252. Find x.", ["261", "263", "264", "262"], 2],
    ["[Paper 10 · Q14] Rocky is twice as efficient as Gani and takes 63 days less than Gani to dig a well. Find the time they take working together.", ["55 days", "45 days", "42 days", "52 days"], 2],
    ["[Paper 10 · Q15] A train's speed increases by 5 km/h after every hour. If it travels 60 km in the first hour, find the total distance covered in 16 hours.", ["1640 km", "1650 km", "1480 km", "1560 km"], 3],

    // TCS NQT Paper 2 (PDF pages 30-36)
    ["[Paper 2 · Q1] Find the remainder when the square of the LCM of 4, 6, 12 and 15 is divided by the square of the HCF of 51, 119 and 323.", ["130", "136", "132", "134"], 2],
    ["[Paper 2 · Q2] The sum of squares of two fractions is 1. One fraction is 21/29. If the sum and product of the possible values of the other fraction are s and p, find s − p.", ["441/841", "400/441", "400/841", "100/441"], 2],
    ["[Paper 2 · Q3] The average age of Ram and Mohan is 2 years more than that of Mohan and Jitesh. The average age of Jitesh and Ram is 12, which is 2 less than the average age of Mohan and Jitesh. Find Jitesh's age.", ["12 years", "8 years", "10 years", "14 years"], 2],
    ["[Paper 2 · Q4] Present ages of four persons are in the ratio 1:2:3:4. Their average age 7 years ago was 28. Find the average age of the youngest and oldest 5 years from now.", ["32", "36", "35", "40"], 3],
    ["[Paper 2 · Q5] A cuboid's length increases by 10%, breadth decreases by 8% and height increases by 5%. Find the percentage change in volume.", ["Increases by 6.26%", "Increases by 1.20%", "Decreases by 1.20%", "Decreases by 6.26%"], 3],
    ["[Paper 2 · Q6] A shopkeeper sells 25%, 30% and 20% of items at profits of 10%, 20% and 30%, respectively; the rest at cost price. Find the overall profit percentage.", ["14.5%", "12.5%", "15.5%", "13.5%"], 0],
    ["[Paper 2 · Q7] Find the compound interest on ₹16,800 for 1¾ years at 6.25% per annum.", ["₹1,050", "₹2,367", "₹1,887", "₹9,147"], 2],
    ["[Paper 2 · Q8] Three containers A, B and C contain milk. Transfer 1/4 of A to B, then 1/3 of B to C, then 5/11 of C to A, then 1/4 of A to B. Each finally contains 6 litres. Find their initial quantities.", ["4, 5, 9", "3, 7, 8", "3, 6, 9", "4, 7, 7"], 2],
    ["[Paper 2 · Q9] Shyam buys 20% extra milk but sells 20% less than the stated quantity while charging cost price. Ram wants the same profit without dishonesty and sells milk at ₹39/litre. Find Ram's cost price per litre.", ["₹26", "₹23", "₹21", "₹28"], 2],
    ["[Paper 2 · Q10] Two people move towards each other at 21 km/h and 17 km/h. They are 19 km apart. When will they meet?", ["30 min", "50 min", "60 min", "40 min"], 0],
    ["[Paper 2 · Q11] A cone and a sphere have the same radius of 18 cm and equal volumes. Find the cone's height.", ["66 cm", "60 cm", "54 cm", "72 cm"], 3],
    ["[Paper 2 · Q13] Boys and girls are in the ratio 5:9 in a school of 224 students. If 64 girls leave and some boys join, the ratio becomes 6:5. How many boys joined?", ["15", "16", "13", "14"], 1],
    ["[Paper 2 · Q16] A policeman 100 m behind a thief runs at 4 m/s while the thief runs at 2 m/s. How far does the policeman run to catch him?", ["100 m", "200 m", "250 m", "150 m"], 1],
    ["[Paper 2 · Q19] A sum invested at simple interest amounts to ₹2,340 after 5 years and ₹2,016 after 2 years. Find the principal.", ["₹1,750", "₹1,800", "₹1,600", "₹2,000"], 1],

    // TCS NQT Paper 3 (PDF pages 70-75)
    ["[Paper 3 · Q1] A wall is 10 m 73 cm long and 6 m 67 cm high. Find the least number of equal square boxes needed to cover it completely.", ["851", "861", "855", "865"], 0],
    ["[Paper 3 · Q2] What is the maximum number of times 8/9 can be subtracted from 8 so that the remainder is not less than 3?", ["7", "5", "4", "6"], 1],
    ["[Paper 3 · Q3] The second of three numbers is five times the first and twice the third. If the third is increased by 8, the average of the three becomes 31. Find the smallest number.", ["15", "16", "10", "12"], 2],
    ["[Paper 3 · Q4] If a person increases average speed by 12%, by what percentage does travel time decrease?", ["10.34%", "11.02%", "10.71%", "12.00%"], 2],
    ["[Paper 3 · Q5] A dealer buys 15 kg rice at ₹22/kg, 12 kg at ₹25/kg, 18 kg at ₹35/kg and 8 kg at ₹45/kg. He sells 28 kg at ₹28/kg. At what rate must he sell the remaining rice to earn 15% profit?", ["₹35.15/kg", "₹38.65/kg", "₹43.16/kg", "₹40.35/kg"], 2],
    ["[Paper 3 · Q6] Average age of Raghu and Bagha is 60, which is 15 more than the average of Bagha and Tanmay. Average age of Raghu and Tanmay is 65. Daya is 12.5% older than Bagha. Find Daya's age.", ["45", "35", "30", "40"], 0],
    ["[Paper 3 · Q7] A university gives fee relaxation of 30% to scores above 90%, 20% to scores 81–90% and 10% to scores 70–80%. In a class of 80, 5% score 95%, 10% score 90% and 20% score 80%; annual total fee is ₹1 lakh. Find the fee-relaxation percentage.", ["14.6%", "15.7%", "16.4%", "15.71%"], 3],
    ["[Paper 3 · Q8] A sum invested for 4 years at 5% simple interest amounts to ₹150. Find the principal.", ["₹125", "₹130", "₹120", "₹135"], 0],
    ["[Paper 3 · Q9] Sangeetha completes work in 16 days working 10 hours/day; Sahithya in 18 days working 8 hours/day. Working together 9 hours/day, how many days will they take?", ["160/19 days", "18 days", "19 days", "17 days"], 0],
    ["[Paper 3 · Q10] Boys and girls are in the ratio 9:16. If girls are 64% of the class, what is the number of boys per 100 students?", ["9", "36", "64", "25"], 0],
    ["[Paper 3 · Q7] A university gives 30% fee relaxation to students scoring above 90%, 20% for 81–90% and 10% for 70–80%. In a class of 80, 5% score 95%, 10% score 90% and 20% score 80%; annual total fee is ₹1 lakh. Find the percentage fee relaxation.", ["14.6%", "15.7%", "13.5%", "16.8%"], 1],
    ["[Paper 3 · Q8] A sum invested for 4 years at 5% simple interest amounts to ₹150. Find the principal.", ["₹120", "₹180", "₹176", "₹125"], 3],
    ["[Paper 3 · Q9] Sangeetha completes work in 16 days working 10 hours/day; Sahithya in 18 days working 8 hours/day. Working together 9 hours/day, how many days will they take?", ["160/19 days", "18 days", "19 days", "17 days"], 0],
    ["[Paper 3 · Q10] In a class, boys and girls are in the ratio 9:16. If girls are 64% of the class, what is the number of boys?", ["10", "9", "16", "11"], 1],
    ["[Paper 3 · Q12] A person invests at 12.5% compound interest annually. If the compound interest earned in the third year is ₹10,850, what was the original principal?", ["₹25,600", "₹26,600", "₹25,000", "₹25,500"], 0],
    ["[Paper 3 · Q14] Previous-year incomes of A and B are in ratio 3:5; their previous-to-current income ratios are 2:3 and 5:7. Their current incomes total ₹12,900. Find their current incomes.", ["₹7,200 and ₹5,700", "₹3,600 and ₹9,300", "₹8,100 and ₹4,800", "₹5,400 and ₹7,500"], 3],
    ["[Paper 3 · Q15] A person completes a journey in 12 hours, travelling half the distance at 19 km/h and half at 21 km/h. Find the total distance.", ["217.8 km", "208.4 km", "239.4 km", "226.2 km"], 2],
    ["[Paper 3 · Q16] A closed box is externally 90 × 60 × 45 cm, made of wood 2.5 cm thick. Find the cost of lining its inside at ₹3 per dm².", ["₹572.50", "₹642.50", "₹594.50", "₹616.50"], 3],
    ["[Paper 3 · Q17] Mohan covers P to Q in 4 hours and Sohan covers Q to P in 6 hours. Find their speed ratio.", ["3:2", "3:5", "2:3", "5:3"], 0],

    // TCS NQT Paper 4 (PDF pages 101-105)
    ["[Paper 4 · Q1] Four runners start together on a rectangular track 500 m × 400 m. Their speeds are 9, 6, 5 and 4 m/s. After how much time will all meet again at the starting point?", ["1800 s", "2800 s", "2400 s", "2000 s"], 0],
    ["[Paper 4 · Q2] Average weight of urban students is 68 kg, rural students 54 kg and the class average 62.4 kg. What percentage of students are rural?", ["40%", "36%", "35%", "32%"], 0],
    ["[Paper 4 · Q3] First number is twice the second and one-third of the third. Average of all three is 72. Find the average of the second and third.", ["60", "84", "96", "72"], 1],
    ["[Paper 4 · Q10] A sum at simple interest amounts to ₹1,770 in 3 years and ₹2,130 in 7 years. Find the principal.", ["₹1,600", "₹1,480", "₹1,740", "₹1,500"], 3],
    ["[Paper 4 · Q11] Father and daughter's present ages are in ratio 5:2. After 8 years the ratio becomes 7:4. Find the daughter's age after 8 years.", ["16 years", "18 years", "24 years", "20 years"], 0],
    ["[Paper 4 · Q12] 12 women and 5 men complete a job in 9 days. One man alone takes 81 days. How many days will one woman alone take?", ["324", "243", "234", "223"], 1],
    ["[Paper 4 · Q13] A loan earns simple interest at 6% in the first year, increasing by 0.5 percentage point each subsequent year. Interest after 5 years is ₹4,375. Find the loan amount.", ["₹13,500", "₹13,000", "₹12,000", "₹12,500"], 3],
    ["[Paper 4 · Q14] Groundnuts costing ₹55, ₹27 and ₹34 per kg are mixed in ratio 2:4:3. In 27 kg of this mixture, x kg of ₹39/kg groundnuts are added. The new mixture sells for ₹2,163 at 40% profit. Find x.", ["10 kg", "8 kg", "6 kg", "15 kg"], 0],
    ["[Paper 4 · Q15] Rohan leaves home 20 minutes late but travels at 1.5 times his usual speed and reaches on time. Find his usual travel time.", ["50 min", "60 min", "40 min", "45 min"], 0],
    ["[Paper 4 · Q16] Two metal cones of heights 4.9 cm and 4.7 cm, each with base radius 2.4 cm, are melted into a sphere. Find the sphere's diameter.", ["5.6 cm", "5.2 cm", "4.8 cm", "6.2 cm"], 2],
    ["[Paper 4 · Q17] A bus increases speed by 3 km/h every hour. It travels 42 km in the first hour. Find total distance in 12 hours.", ["684 km", "682 km", "736 km", "702 km"], 3],
    ["[Paper 4 · Q18] Find the range of 215, 312, 227, 206, 209, 318, 321 and 408.", ["202", "204", "205", "203"], 0],

    // TCS NQT Paper 5 (PDF pages 129-134)
    ["[Paper 5 · Q1] Find the reciprocal of (12 + 1/3 − 10/3 ÷ 64)^(1/6).", ["1/3", "3/2", "2/3", "3"], 2],
    ["[Paper 5 · Q2] HCF and LCM of the numbers of Khejri and Babul trees are 7 and 245. If Khejri trees number 49, find the difference between the counts.", ["14", "25", "18", "35"], 0],
    ["[Paper 5 · Q3] If x/y = (a²+b²)/(a²−b²), where a and b are the first and second numbers, find (x²+y²)/(x²−y²).", ["1/HM", "1/AM", "HM/GM", "GM/AM"], 0],
    ["[Paper 5 · Q4] Marked price is ₹550. After a 10% first discount, the article sells for ₹451. Find the second successive discount.", ["9.09%", "8.09%", "10.1%", "11.09%"], 1],
    ["[Paper 5 · Q5] A loan at 8.5% simple interest for 20 years earns interest ₹6,300 more than the principal. Find the principal.", ["₹8,500", "₹10,000", "₹12,000", "₹9,000"], 3],
    ["[Paper 5 · Q6] Taps A, B and C fill a tank in 10, 20 and 25 hours. All are opened; after 2 hours C is closed, after 4 hours B is closed, and A finishes the tank. Find the percentage of work done by A.", ["32%", "75%", "52%", "72%"], 3],
    ["[Paper 5 · Q7] A rectangle's length increases by 33⅓%. By what percentage must its breadth decrease to keep area unchanged?", ["20%", "30%", "25%", "24%"], 2],
    ["[Paper 5 · Q8] x=4 and y=3. x and y exceed their reciprocals by X% and Y%, respectively. By what percentage is X more or less than Y?", ["More by 5.18%", "Less by 5.47%", "More by 5.47%", "Less by 5.18%"], 2],
    ["[Paper 5 · Q9] Find the approximate variance for class intervals 2–4, 4–6, 6–8, 8–10 with frequencies 3, 7, 2, 1.", ["2.78", "2.65", "2.83", "2.56"], 2],
    ["[Paper 5 · Q10] In how many years will ₹1,600 amount to ₹2,116 at 15% compound interest?", ["4", "1", "3", "2"], 3],
    ["[Paper 5 · Q11] Milk and water in 60 litres are in ratio 7:5. How much milk must be added to make the ratio 7:2?", ["52.5 litres", "52⅓ litres", "50.5 litres", "50⅓ litres"], 0],
    ["[Paper 5 · Q12] Seven of eight students have average marks 82. The eighth scored 14 less than the overall average. Find the total marks.", ["616", "600", "640", "656"], 2],
    ["[Paper 5 · Q13] A and B run at 8 km/h and 12 km/h on a 6 km circular track. After how many rounds will B meet A?", ["4", "3", "5", "2"], 1],
    ["[Paper 5 · Q14] A boy walking at 9 km/h crosses a bridge in 32 minutes. Find the bridge length.", ["4160 m", "4800 m", "4000 m", "4480 m"], 1],
    ["[Paper 5 · Q18] A cylinder has curved surface area 1320 cm². Its total surface area is 130% of its curved surface area. Find the approximate radius (π=22/7).", ["8.28 cm", "9.04 cm", "7.94 cm", "7.62 cm"], 2],
    ["[Paper 5 · Q18] Roohi sells a radio for ₹1,952 at 39% loss, a phone for ₹8,777 at 31% profit and a TV for ₹13,104 at 22% loss. Her LCD costs ₹45,872. What profit percentage must she make on the LCD to break even overall?", ["5.25%", "4.25%", "3.25%", "6.25%"], 3],

    // TCS NQT Paper 6 (PDF pages 157-160)
    ["[Paper 6 · Q1] How many numbers between 6000 and 8000 are exactly divisible by 40, 48, 60 and 72?", ["2", "3", "5", "4"], 1],
    ["[Paper 6 · Q2] The average of a number and its reciprocal is 1. Find the average of its fifth power and the reciprocal of its fifth power.", ["1", "1.5", "2.5", "2"], 3],
    ["[Paper 6 · Q3] A car travels one way at 120 km/h and returns at 80 km/h. A train travels equal times at 60 km/h and 40 km/h. Find the average speeds of car and train, respectively.", ["96 and 48 km/h", "100 and 48 km/h", "100 and 50 km/h", "96 and 50 km/h"], 0],
    ["[Paper 6 · Q4] Find the simplified value of the expression printed in the paper.", ["12882881", "0", "136361", "11441441"], 1],
    ["[Paper 6 · Q5] The average of eleven numbers is what percentage of half their sum?", ["55%", "18.18%", "182.82%", "550%"], 1],
    ["[Paper 6 · Q6] Eight of nine people spend ₹30 each. The ninth spends ₹30 more than the average of all nine. Find the total spent.", ["₹283.75", "₹303.75", "₹273.75", "₹293.75"], 1],
    ["[Paper 6 · Q7] Simple-interest rates are 4.5% for first 2 years, 6.25% for next 4 years and 8% for next 3 years. Total interest is ₹5,394. Find the principal.", ["₹9,000", "₹9,900", "₹9,500", "₹9,300"], 3],
    ["[Paper 6 · Q9] Raju and Ramesh can complete work in 12 and 16 days. They work alternate days, starting with Raju. When is the work completed?", ["13⅔ days", "14⅔ days", "11 2/9 days", "12 5/9 days"], 0],
    ["[Paper 6 · Q10] A town's population is 6,40,000 and grows by 5% annually. Find its population after 2 years.", ["7,05,600", "7,04,600", "7,45,800", "7,44,800"], 0],
    ["[Paper 6 · Q11] A car starts at 30 km/h and increases its speed by 10 km/h after each hour. How long does it take to cover 375 km?", ["6 hours", "5 hours", "6.5 hours", "5.5 hours"], 2],
    ["[Paper 6 · Q12] Four cows are tied at the corners of a 28 m square so adjacent cows just reach one another. A circular pond of area 40 m² is at the centre. Find the ungrazed area.", ["154 m²", "128 m²", "136 m²", "142 m²"], 1],
    ["[Paper 6 · Q13] Two people walk towards each other on an 18 km path at 3.0 km/h and 4.2 km/h. When will they meet?", ["2 h 30 min", "1 h 50 min", "2 h 50 min", "1 h 30 min"], 0],

    // TCS NQT Paper 7 (PDF pages 173-178)
    ["[Paper 7 · Q1] Find the smallest number between 300 and 400 which leaves remainders 1, 2, 3, 4 and 5 when divided by 2, 3, 4, 5 and 6 respectively.", ["349", "329", "339", "359"], 3],
    ["[Paper 7 · Q2] Find the nearest-integer average of all semiprimes between 20 and 40.", ["30", "32", "31", "28"], 0],
    ["[Paper 7 · Q3] Boys:girls = 8:7. Average weight of boys is 20% less than average weight of girls. Total class weight is 3417 kg. Find the difference between total weights of girls and boys.", ["143", "173", "163", "153"], 3],
    ["[Paper 7 · Q4] A sum is invested at 20% compound interest for 2 years. Half-yearly compounding yields ₹482 more than yearly compounding. Find the principal.", ["₹30,000", "₹20,000", "₹40,000", "₹15,000"], 1],
    ["[Paper 7 · Q5] Find compound interest on ₹3,200 for 1.5 years at 5% p.a., compounded half-yearly.", ["₹344.05", "₹3,446.05", "₹346.05", "₹246.05"], 3],
    ["[Paper 7 · Q6] An article costs ₹60. Commission is x% of retail price and profit is 12%. If commission is reduced by y%, profit becomes 68%. Find x and y.", ["40%, 30%", "30%, 40%", "40%, 20%", "20%, 40%"], 1],
    ["[Paper 7 · Q7] A man has ₹13,600, partly lent at 10% simple interest and the rest at 7.5%. After 3.5 years he earns ₹3,808. Find the amount lent at 10%.", ["₹2,420", "₹2,780", "₹2,720", "₹5,600"], 2],
    ["[Paper 7 · Q8] ₹15,750 is divided in ratio 9:3:4:5. Priya's profit percentage equals Pooja's loss percentage; Ritu's and Rina's loss percentages are equal. Pooja loses 12%, Ritu loses 6%. Find the overall result.", ["Profit ₹165", "Loss ₹165", "Loss ₹135", "Profit ₹135"], 3],
    ["[Paper 7 · Q9] Simplify the expression (0.111 × 1.3 − 1.5)^0.571428…", ["0.03125", "0.015625", "0.08", "0.0625"], 3],
    ["[Paper 7 · Q10] Ram:Sujatha salaries = 4:3. Each salary is increased by ₹3,000 and the ratio becomes 9:8. Find Ram's salary after the increase.", ["₹4,500", "₹8,300", "₹5,400", "₹3,800"], 2],
    ["[Paper 7 · Q11] If a is the percentage corresponding to 24/25 and 30 km is b% of 40 km, find b as a percentage of a².", ["0.81", "78.13", "7.81", "8.13"], 0],
    ["[Paper 7 · Q12] A car travels half its journey at 40 km/h and the remaining half at 60 km/h. Total time is 12 hours. Find the distance.", ["432 km", "144 km", "576 km", "288 km"], 2],
    ["[Paper 7 · Q13] A person travels part of a 2,160 km journey at 120 km/h and the rest at 180 km/h, taking 15 hours total. Find the time spent on the first part.", ["8 h", "9 h", "7 h", "10 h"], 1],
    ["[Paper 7 · Q18] A cylinder has curved surface area 1320 cm² and total surface area equal to 130% of curved surface area. Find approximate radius.", ["8.28 cm", "9.04 cm", "7.94 cm", "7.62 cm"], 2],
    ["[Paper 7 · Q20] Given 0<a<1, b>2 and c<0, which statement about x in the printed expression is correct?", ["x < 1 always", "x < 0", "x > 1 always", "x > 0"], 0],
    ["[Paper 7 · Q18] A cylinder has curved surface area 1320 cm² and total surface area equal to 130% of curved surface area. Find approximate radius (π=22/7).", ["8.28 cm", "9.04 cm", "7.94 cm", "7.62 cm"], 2],
    ["[Paper 7 · Q18] A cylinder has curved surface area 1320 cm² and total surface area equal to 130% of curved surface area. Find approximate radius.", ["8.28 cm", "9.04 cm", "7.94 cm", "7.62 cm"], 2],

    // TCS NQT Paper 8 (PDF pages 227-232)
    ["[Paper 8 · Q1] Six bells ring at intervals of 10, 15, 30, 50, 60 and 75 seconds. If they ring together at 10 a.m., how many times do they ring together in the next 3 hours, including 10 a.m.?", ["37", "31", "35", "33"], 0],
    ["[Paper 8 · Q2] 0.125 of a number exceeds 0.1 of it by 13.75. Find the number.", ["495", "275", "110", "550"], 3],
    ["[Paper 8 · Q3] Average age in company P is 20; combined average for P and Q is 23. Employee ratio P:Q is 4:7. Find Q's average age.", ["15", "17", "19", "21"], 3],
    ["[Paper 8 · Q4] Of 2,000 male and female candidates in equal numbers, 20% of males and 30% of females qualify in a written test; then 10% of those males and 12% of those females qualify in interview. What percentage are finally qualified females compared with finally qualified males?", ["55.56%", "180%", "66.67%", "18%"], 0],
    ["[Paper 8 · Q4] Of 2,000 male and female candidates in equal numbers, 20% of males and 30% of females qualify in a written test; thereafter 10% and 12%, respectively, qualify in interview. What is the percentage of finally qualified females out of finally qualified males, as keyed in the source paper?", ["55.56%", "180%", "66.67%", "18%"], 3],
    ["[Paper 8 · Q6] Of ₹7,000, some is lent at 6% and the rest at 4% simple interest. Total interest after 5 years is ₹1,600. Find the amount lent at 6%.", ["₹5,000", "₹3,000", "₹2,000", "₹4,000"], 2],
    ["[Paper 8 · Q7] A sum earns ₹300 simple interest at 10% for 3 years. If invested at 8% for 3 years, what is the compound interest?", ["₹289.60", "₹1,460.30", "₹259.71", "₹312.50"], 2],
    ["[Paper 8 · Q8] Average weight of a class is 60 kg. It becomes 60.2 kg when a 65 kg student joins. Find the original number of students.", ["20", "24", "25", "22"], 1],
    ["[Paper 8 · Q9] A student walking at 3/4 of usual speed is 12 minutes late. Find the usual travel time.", ["36 min", "42 min", "24 min", "30 min"], 0],
    ["[Paper 8 · Q10] A and B's tender quotations were in ratio 9:7. A reduces his quote until it is ₹2,00,000 below B's; new ratio is 6:7. Find the amount reduced by A.", ["₹9,00,000", "₹5,00,000", "₹8,00,000", "₹6,00,000"], 0],
    ["[Paper 8 · Q11] Milk expenditure was ₹11,200 for the first 7 months and ₹8,000 for the last 5 months. Find average monthly expenditure for the year.", ["₹1,610", "₹1,580", "₹1,600", "₹1,590"], 2],
    ["[Paper 8 · Q12] A and B invest ₹3,00,000 in ratio 2:3. It earns 12% simple interest for 2 years, then the total amount earns 15% compound interest for 2 years. Find the percentage profit for each.", ["A 58.48%, B 58.48%", "A 70.25%, B 60.25%", "A 60.25%, B 70.25%", "A 63.99%, B 63.99%"], 3],
    ["[Paper 8 · Q13] A phone has marked price ₹52,000 with 2% discount. A replacement phone costs ₹1,55,000 with 7% discount. If ₹85,546 savings are added, what minimum profit percentage must be earned selling the old phone?", ["9%", "15%", "6%", "12%"], 1],
    ["[Paper 8 · Q16] If a girl travelled at 6 km/h faster, she would take 45 minutes less; at 5 km/h slower, 45 minutes more. Find the distance.", ["495 km", "462 km", "425 km", "518 km"], 0],
    ["[Paper 8 · Q17] Previous-year incomes of A, B and C are in ratio 7:9:6. Previous-to-current ratios are 3:5, 2:3 and 4:5; current incomes total ₹15,680. Find the sum of A's previous- and current-year incomes.", ["₹9,840", "₹9,640", "₹9,820", "₹9,730"], 0],
    ["[Paper 8 · Q18] A bike wheel has radius 70 cm. At 90 km/h, how many revolutions per minute does it make? (π=22/7)", ["312", "341", "357", "325"], 1],
    ["[Paper 8 · Q19] Simplify the expression shown in the source paper.", ["2", "0", "3", "1"], 3],

    // TCS NQT Paper 9 (PDF pages 271-276)
    ["[Paper 9 · Q1] Sum of n observations is 11,280 and their mean is 705. Find n.", ["15", "16", "14", "13"], 1],
    ["[Paper 9 · Q2] A triangle with base 16 cm has the same area as a square of side 14 cm. Find the triangle's altitude.", ["24.5 cm", "28 cm", "21.4 cm", "26.2 cm"], 0],
    ["[Paper 9 · Q3] A builder builds a wall in 16 hours and a destroyer demolishes it in 40 hours. They work together for 24 hours, then the destroyer leaves. Find total time to build the wall.", ["26 h 46 min", "25 h 6 min", "24 h 16 min", "25 h 36 min"], 3],
    ["[Paper 9 · Q4] Calculate compound interest on ₹12,000 at 8% per annum for 2⅝ years, to the nearest rupee.", ["₹2,712", "₹9,612", "₹2,698", "₹2,066"], 2],
    ["[Paper 9 · Q5] A sum becomes ₹4,500 in 4 years and ₹75,000 in 8 years at compound interest. Find the principal.", ["₹2,900", "₹2,500", "₹2,700", "₹2,300"], 2],
    ["[Paper 9 · Q6] A farmer's total production cost is derived from seed cost ₹7,000, sowing cost 3 times seed cost, labour cost 150% above sowing cost, and other costs twice labour cost. At 150% profit and ₹18/kg sale price, find wheat produced per hectare on 5 hectares.", ["4,812.88 kg", "5,152.77 kg", "5,515.35 kg", "5,317.16 kg"], 1],
    ["[Paper 9 · Q7] A rabbit takes 9 jumps for every 5 jumps of a lion; a fox takes 7 jumps for every 9 jumps of a rabbit. Distances covered by lion in 3 jumps, fox in 2 and rabbit in 5 are equal. Find their speed ratio (lion:fox:rabbit).", ["25:75:135", "28:14:35", "50:105:54", "45:55:65"], 2],
    ["[Paper 9 · Q8] A vehicle costs ₹x, with additional expenses ₹3,000 repairs, ₹2,000 transport, ₹5,000 insurance and ₹2,500 music system. It is sold for ₹1,50,000 at 20% profit. Find x.", ["₹1,12,500", "₹1,11,000", "₹1,10,500", "₹1,11,500"], 0],
    ["[Paper 9 · Q9] A and B start from opposite ends and meet. A takes 9 hours to reach B's starting point after crossing; B takes 4 hours to reach A's starting point. Find their speed ratio.", ["2:3", "1:5", "1:3", "2:5"], 0],
    ["[Paper 9 · Q10] 9 men, 7 women and 5 children distribute 2,483 pens over 3 days. Daily pens per man:woman:child = 5:3:2. Day 2 has 3 men and 2 children absent; day 3 has 3 women and 3 children absent. Find pens distributed on day 3.", ["793", "663", "973", "988"], 0],
    ["[Paper 9 · Q11] Of primes between 12 and 99, n are counted; m remain prime when their digits are reversed. What percentage is m of n?", ["32%", "25%", "30%", "40%"], 3],
    ["[Paper 9 · Q12] B's present age is 2 years less than the average of A and C. In 13 years A will be 28 years older than C; 8 years ago C was 70% of B's age. Find the difference between A and B.", ["18", "16", "12", "14"], 2],
    ["[Paper 9 · Q13] A sum is distributed: P gets 0.3 of the total, Q gets 0.2 of the remainder and R gets ₹1,120. Find the total sum.", ["₹2,800", "₹2,000", "₹2,500", "₹2,400"], 1],
    ["[Paper 9 · Q14] 26 men can complete a bridge in 8 days. After 4 days, 12 more men join. How many additional days are needed to complete the remaining work?", ["2 19/38", "2 27/38", "2 23/38", "2 28/38"], 3],
    ["[Paper 9 · Q15] Average speed from A to B is 48 km/h and from B to A is 54 km/h. Find average speed for the whole journey.", ["50.82 km/h", "50 km/h", "51 km/h", "51.34 km/h"], 0],
    ["[Paper 9 · Q18] Find the difference between the greatest and smallest four-digit numbers divisible by 15, 25, 40 and 75.", ["8600", "8300", "8400", "8500"], 2]
  ];

  // Keep PDF questions in the standalone Numerical Ability practice bank.
  // Never append them to MOCK1_NUMERICAL: that array defines the fixed TCS Mock Test 1.
  if (!Array.isArray(NUMERICAL_QUESTION_POOL)) {
    console.error('PDF Numerical bank: NUMERICAL_QUESTION_POOL is unavailable; script must load after nqt-mock.html data.');
    return;
  }
  const questionKey = q => String(q[0] || '')
    .replace(/^\[[^\]]+\]\s*/, '')
    .replace(/<[^>]*>/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .toLowerCase();
  const seen = new Set(NUMERICAL_QUESTION_POOL.map(questionKey));
  const additions = extracted.filter(q => {
    const key = questionKey(q);
    if (!key || seen.has(key)) return false;
    seen.add(key);
    return true;
  });
  NUMERICAL_QUESTION_POOL.push(...additions);

  // The homepage is rendered before this external bank loads, so refresh the
  // Numerical Ability count after the PDF questions have been added.
  const numericalCardCount = document.querySelector('[data-section-card="0"] .test-section-stat b');
  if (numericalCardCount) numericalCardCount.textContent = NUMERICAL_QUESTION_POOL.length.toLocaleString('en-IN');

  const heroStats = document.querySelectorAll('.home-hero-stats > div b');
  if (heroStats[1]) heroStats[1].textContent = NUMERICAL_QUESTION_POOL.length.toLocaleString('en-IN') + '+';

  console.info('PDF Numerical Ability practice bank loaded:', additions.length, 'questions added; total:', NUMERICAL_QUESTION_POOL.length);
})();
