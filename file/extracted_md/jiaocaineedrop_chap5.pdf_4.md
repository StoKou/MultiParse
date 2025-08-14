(d)

(e)

Parsingstack Input Action 1 \$0 int $\mathbf { x } , \mathbf { y } , \mathbf { z } \ S$ shift 3 2 \$0int3 x,y,z\$ reduce 2 3 \$0T2 x,y,z\$ shift 6 4 \$0T2id6 y,z\$ reduce 5 5 \$0T2V5 $, y , z S$ shift7 6 \$0T2V5,7 y,z\$ shift 8 7 \$0T2V5,7id8 1， $\mathbf { z } \ S$ reduce 4 8 \$0T2V5 $\mathbf { z } \ S$ shift7 9 \$0T2V5,7 $\mathbf { z } \ S$ shift 8 10 $\$ 023,456,7i d8$ $\$ 5$ reduce 4 11 $\$ 023,45$ $\$ 5$ reduce 1 12 \$0D1 \$laccept W D→.TV,S] [D'→.D,\$] D [D'→D.,\$] ① pro.l [T→.int,id] [T→.float,id] T [V→.V,id,\$/,] [V→.id,\$/,] int float ② id [T→int.,id] [T→float.,id] ? KnCoursj v→id.,\$/,] ⑥ dy 1 [v→v,.id,s] id v→Vid.,s 5 1S L

(f) The LALR(1) parsing table is the same as the SLR(1) parsing table shown in (c).

# Exercise 5.10

We use similar language to that on page 210, with appropriate modifications:

The SLR(l) parsing algorithm.Let $s$ be the current state whose number is at the top of the parsing stack. Then actions are defined as follows:

(1) If state $s$ contains any item of the form $A \to { \bf { d } } . X \beta$ ,where $X$ is a terminal,and $X$ is the next token in the input string,then the action is to remove the current input tokenand push onto the stack the number of the state containing the item $A \to \alpha X . { \beta }$