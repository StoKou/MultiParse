| Constant | Value | Meaning |
| --- | --- | --- |
| kAlertStdAlertOKButton | 1 | The eOK1 push button. The default text for this push button is "OK'".  |
| kAlertStdAlertCancelButton | 2 | The Cancel push button n (optional). The default text for this push button is "Cancel'.  |
| kAlertStdAlertOtherButton | 3 | A third push button (optional). The e default text for this push button is 'Don't Save'.  |
| kAlertStdAlertHelpButton | 4 | The Help push button n (optional). |

## Creaing Dalog Boxes

Dialog boxes may be created in one of two ways

Using the function GetNewDialog. which takes descriptive information about the dialog from dialog (*DLoG") and extended dialog ('dlgx') resources. The resource ID of the DLOG' and " d1gx* resources must be the same, and is passed in the first parameter of this function

Esn HnGrGnGrcLnLceren n t cnc fomon
or
passed in the parameters of

## Historical Note

The extended dialog resource and the NewFeaturesDialog function were introduced with OS 8 and CMCESENSNCE54S35T5313753300 aiaosrcnsAneancnlos nd n s adncongn
dialogs. Unlike NewDialog
resource.

If NuLL is specified as the second parameter in the GetNewDialog call, GetNewDialog itself creates a non-O
and movable modal
hecscsmcsnandernoctnds ondondcendndesdnona when the user dismisses the dialog.
winwscLcascuncanon oneadnon daoc nwresdne
and specify the pointer to that memory
GetNewDialog call.

secescndtscncn nc dn ncnd cdo sucur be created, and onte t te dalo struture ille eture to t allin funtion

## TheDalog Strucure

alog structure created by the GetNewpialog all is efned b he data type DialogRecord

The di

struct DialogRecord
{
WindowRecord window; // Dialog's window record.
Handle items; // Item list resource.
TEHandle textH; // Current editable text item-
SInt16 editField; // Editable text item number minus l. SInt16 editOpen; // (Used internally.)
SInt16 aDefItem; // Default push button item number-};
typedef struct DialogRecord DialogRecord;
typedef DialogRecord *DialogPeek;

Note that the dialog structure includes a window structure field. The Dialog Manager sets the windowKind field of this window structure to kDialogWindowKind.
