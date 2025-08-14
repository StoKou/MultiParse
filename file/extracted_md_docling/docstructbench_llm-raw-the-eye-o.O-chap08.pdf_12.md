| Constant                 | Value   | Meaning                                                                             |
|--------------------------|---------|-------------------------------------------------------------------------------------|
| KAlertstdAlertOKButton   |         | The OK push button。 The default text for this push button is                        |
|                          |         | The Cancel push button (optional). The default text for this push button is Cancel  |
|                          |         | A third push button (optional). The default text for this push button is Don t Save |
| KAlertStdAlertHeIpButton |         | The Help push button (optional):                                                    |

## Creating Dialog Boxes

- Using the function GetNewDialog, which takes descriptive information about the dialog from and extended dialog ('dl8x The resource ID of the DLOG and 4188
- NewDialog, NewColorDialog, OI NewFeaturesDialog, Which take descriptive information Using

## Historical Note

The extended dialog resource and the NewFeaturesDialog function were introduced with OS 8 and the Appearance Manager。 NewFeaturesDialog should be used to create Appearance-compliant dialogs。 parameter containing the same flags you would set in an extended dialog specified as the second parameter in the GetNewDialog call, GetVewDialog itself creates a nonrelocatable block for the dialog structure。 Passing NULL is appropriate for modal and movable modal when the user dismisses the dialog: However, in order tO avoid fragmentation effects, you should memory GetNewDialog call。 heap

a Window structure will be created, and pointer to the dialog structure will be returned to the calling function。

## The Structure Dialog

DialogRecord

```
IindowRecord window; Dialog window record Handle Item LesouTCe TEHandle textH; Current editable item _ SInt16 editField; Bditable item number minus 1 editOpen; (Used internally . SInt16 aDefltem; Default push button item number
```

};

typedef DialogRecord typedef DialogRecord DialogRecord;

Note that the dialog structure includes Window structure feld。 The Dialog Manager Sets the