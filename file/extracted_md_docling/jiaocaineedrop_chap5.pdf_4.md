<!-- image -->

| Parsingstack                                             | Input   | Action   |
|----------------------------------------------------------|---------|----------|
| 1 2 $0 int 3 3  $0T2 $0T2 I5 ; 8 $0T2 I5 9 10 11 12 $0D1 | int     | Ishift 3 |
|                                                          |         | reduce 2 |
|                                                          |         | Ishift 6 |
|                                                          | 'Y,28   |          |
|                                                          | Y,28    |          |
|                                                          |         | reduce 4 |
|                                                          | 28      | Shift 7  |
|                                                          | 28      | Shift 8  |
|                                                          | $       | reduce 4 |
|                                                          | $       | reduce 1 |
|                                                          |         | accept   |
|                                                          | $       |          |
| [D [工 int id]                                            | [D      | 81 ] O。  |

The

We use similar language to that On page 210, with appropriate modifications:

Parsing stack. Then actions are defined as follows: tOP

Istate s contains any item of the form A next token in the input string, then the action is to remove the current input token and Onto Push