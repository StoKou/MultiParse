## ar eter etan arame

## eripheral Control Status

The SMP $\mathrm{C}$ outputs the peripheral control status to the status register (SR) when the SMPC control mode is used. The status register (SR) is a register that can be read without regard for the INTBACK command. However, when the register is read when the INTBACK command is not in use, all bits except the RESB bit will be undefined.

| SR | bit7 |  | bitO |
| SR | 1 | PDL | NPE | RESB | P2MD1 | MD1 P1MDO |
| P1MD: | Port 1 Mode 10:Unused 00: 15-byte mode (Returns peripheral data up to a maximum of 15 bytes.) 01: 255-byte mode (Returns peripheral data up to a maximum of 255 bytes. 11:O-bvte mode (Port is not accessed)  |
| P2MD: Port 2 Mode 记 10:Unused 00: 15-byte mode (Returns peripheral data up to a maximum of 15 bytes.) 01: 255-byte mode (Returns peripheral data up to a maximum of 255 bytes. 4.ALAADH1  |
| RESB: | t.-oyemoce rols 10t d6055ee. Reset Button Status Bit 1： 0: Reset Button OFF Reset Button ON HA Reading without regard for INTBACK command is possible. (Shows |
| NPE: | 1:DAmAininAdatA olaooiedolyPEANne Remaining Peripheral Existence Bit 0：No remaining data  |
| PDL: | adt Peripheral Data Location Bit 0: 2nd or above peripheral data 1-1ctnerinheraldata  |
| bit7: | Always t 装 |

igure 3 Peripheral Control Status
