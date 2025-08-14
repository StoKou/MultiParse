<table><tr><td>UAT</td><td>C++</td></tr><tr><td>UAT</td><td>Finance</td></tr></table>

In addition,we define that“an employee fitsa job” if and only if the employee has all skills that are needed by the job.

Please write relational algebra expressions for the following queries.

1）Find the name of female employees who have at least one skill needed by the “DEV" job.   
2）Find the names of employees who fit the“DEV" job.

# 2. SQL Query (20 points,5 points each)

Consider the relational schemas given in problem1, please write SQL statements to meet the following requests.

1）Find the employees who have not any skills.   
2）Find the jobs that need at least “Java”and $\mathrm { } ^ { 6 6 } \mathrm { C } + + \mathrm { } ^ { , , }$ skills.   
3) Find the names of employees who have the maximum number of skills among all   
employees.   
4）Find the employees who fit both the“DEV”and“UAT" jobs.

# 3.Embedded SQL (10 points)

Based on the schemas defined in problem1, the following embedded SQL program accepts the id of an employee as input,and output all skills of the employee.Please fill in the blanks of the program.   
main(）

{ EXEC SQL INCLUDE SQLCA; EXEC SQL BEGINDECLARE SECTION; char id[10]; char skill[20]; EXECSQLENDDECLARESECTION; EXECSQL CONNECT TO skill_db USER use1 USING passWord1; EXEC SQL DECLARE skill_cursor CURSOR for $\textcircled{1}$ printf("please input employee id :"); scanf ("%s",id); EXEC SQL ② for(; ;) { EXEC SQL $\textcircled{3}$ ， if( $\textcircled{4}$ ）break; printf(“%s\ n”,id); }