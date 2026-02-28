# SNMP MIB module (CISCO-MGX82XX-DSX1-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MGX82XX-DSX1-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:50:33 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(dsx1Line,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "dsx1Line")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoMgx82xxDsx1MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 58)
)
if mibBuilder.loadTexts:
    ciscoMgx82xxDsx1MIB.setRevisions(
        ("2003-03-31 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMgx82xxDsx1MIB.setLastUpdated("200303310000Z")
if mibBuilder.loadTexts:
    ciscoMgx82xxDsx1MIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMgx82xxDsx1MIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMgx82xxDsx1MIB.setDescription("The MIB module to configure DS1/E1 interface objects. This mib also contains the alarm configuration of DS1/E1 interfaces. This mib is supported in T1/E1 service modules.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Dsx1CnfGrp_ObjectIdentity = ObjectIdentity
dsx1CnfGrp = _Dsx1CnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1)
)
_Dsx1CnfGrpTable_Object = MibTable
dsx1CnfGrpTable = _Dsx1CnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1)
)
if mibBuilder.loadTexts:
    dsx1CnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CnfGrpTable.setDescription("The DS1/E1 Configuration table. The table size is given by the value of lineNumofValidEntries ")
_Dsx1CnfGrpEntry_Object = MibTableRow
dsx1CnfGrpEntry = _Dsx1CnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1)
)
dsx1CnfGrpEntry.setIndexNames(
    (0, "CISCO-MGX82XX-DSX1-MIB", "lineNum"),
)
if mibBuilder.loadTexts:
    dsx1CnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CnfGrpEntry.setDescription("An entry in the DS1 Configuration table.")


class _LineNum_Type(Integer32):
    """Custom type lineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_LineNum_Type.__name__ = "Integer32"
_LineNum_Object = MibTableColumn
lineNum = _LineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 1),
    _LineNum_Type()
)
lineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineNum.setStatus("current")
if mibBuilder.loadTexts:
    lineNum.setDescription("This object is the identifier of a DS1/E1 Interface on a managed device. If there is an ifEntry that is directly associated with this and only this DS1/E1 interface, it should have the same value as ifIndex. Otherwise, number the ds1LineIndices with an unique identifier following the rules of choosing a number that is greater than ifNumber and numbering the inside interfaces (e.g., equipment side) with even numbers and outside interfaces (e.g, network side) with odd numbers. The supported ranges depend upon the type of the card(4 port/8 port etc): For 4 port card : 1 - 4 For 8 port card : 1 - 8 For 2 Port Channelized card : 56 (28*2).")


class _LineConnectorType_Type(Integer32):
    """Custom type lineConnectorType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("db15", 1),
          ("bnc", 2),
          ("rj48", 3),
          ("unused", 4),
          ("smb", 5))
    )


_LineConnectorType_Type.__name__ = "Integer32"
_LineConnectorType_Object = MibTableColumn
lineConnectorType = _LineConnectorType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 2),
    _LineConnectorType_Type()
)
lineConnectorType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineConnectorType.setStatus("current")
if mibBuilder.loadTexts:
    lineConnectorType.setDescription("This variable indicates the connector as well as the backcard type. 1 = T1; 2 = E1. This field is set to unused(4) for FRSM-VHS cards.")


class _LineEnable_Type(Integer32):
    """Custom type lineEnable based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enable", 2),
          ("modify", 3))
    )


_LineEnable_Type.__name__ = "Integer32"
_LineEnable_Object = MibTableColumn
lineEnable = _LineEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 3),
    _LineEnable_Type()
)
lineEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineEnable.setStatus("current")
if mibBuilder.loadTexts:
    lineEnable.setDescription("This variable disables, enables or modifies a line 1 - disable 2 - enable 3 - modify In FRSM-2CT3, if the DS3 line is enabled, then the DS1 channels for that line will all be automatically enabled. No independent enable/disable is allowed for each of the 28 DS1 lines in FRSM-2CT3.")


class _LineType_Type(Integer32):
    """Custom type lineType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("dsx1ESF", 1),
          ("dsx1D4", 2),
          ("dsx1E1", 3),
          ("dsx1E1CRC", 4),
          ("dsx1E1MF", 5),
          ("dsx1E1CRC-MF", 6),
          ("dsx1E1clearchannel", 7),
          ("dsx1E1Q50", 8),
          ("dsx1E1Q50CRC", 9))
    )


_LineType_Type.__name__ = "Integer32"
_LineType_Object = MibTableColumn
lineType = _LineType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 4),
    _LineType_Type()
)
lineType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineType.setStatus("current")
if mibBuilder.loadTexts:
    lineType.setDescription("This variable indicates the variety of DS1 Line implementing this circuit. The type of circuit affects the number of bits per second that the circuit can reasonably carry, as well as the interpretation of the usage and error statistics. The values, in sequence, describe: TITLE: SPECIFICATION: dsx1ESF Extended SuperFrame DS1 dsx1D4 AT&T D4 format DS1 dsx1E1 CCITT Recommendation G.704 (Table 4a) dsx1E1-CRC CCITT Recommendation G.704 (Table 4b) dsxE1-MF G.704 (Table 4a) with TS16 multiframing enabled dsx1E1-CRC-MF G.704 (Table 4b) with TS16 multiframing enabled dsx1E1clearchannel E1 clear channel, all DS0s can be used dsx1E1Q50 G.704 (table 14) In TS16 bits 5,7,8 will be set to 100 for all other cases bits 5,7,8 will have a value of 111. dsx1E1Q50CRC same as dsx1E1Q50 but with CRC. NOTE: All E1, E1-CRC, E1-MF or E1-CRC-MF are using DS0 on slot 1 for signaling and E1-MF or E1-CRC-MF use DS0 on slot 17 for synchronization. (Slot 1 and 16 is based on index 1 to 32 DS0) All DS0s can be used for any port when lineType is dsx1E1clearchannel. On a CESM card, only 'dsx1E1clearchannel' option is supported. When the lineType is dsx1E1Q50 the bits 5,7,8 of TS16 of frame zero will be forced to 100 else it will be 111. The default value for T1 is 'dsx1ESF' and for E1 is 'dsx1E1CCS'.")


class _LineCoding_Type(Integer32):
    """Custom type lineCoding based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("dsx1JBZS", 1),
          ("dsx1B8ZS", 2),
          ("dsx1HDB3", 3),
          ("dsx1AMI", 4),
          ("unused", 5))
    )


_LineCoding_Type.__name__ = "Integer32"
_LineCoding_Object = MibTableColumn
lineCoding = _LineCoding_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 5),
    _LineCoding_Type()
)
lineCoding.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineCoding.setStatus("current")
if mibBuilder.loadTexts:
    lineCoding.setDescription("This variable describes the variety of Zero Code Suppression used on the link, which in turn affects a number of its characteristics. dsx1JBZS(1): refers the Jammed Bit Zero suppression in which the AT&T specification of at least one pulse every 8 bit periods is literally implemented by forcing a pulse in bit 8 of each channel. Thus, only seven bits per chan- nel, or 1.344 Mbps, is available for data. dsx1B8ZS(2): refers to the use of a specified pattern of normal bits and bipolar violations which are used to replace a sequence of eight zero bits. E1 links, with or without CRC, use dsx1HDB3 or dsx1AMI. dsx1AMI(4): refers to a mode wherein no zero code suppression is present and the line encoding does not solve the problem directly. In this application, the higher layer must provide data which meets or exceeds the pulse density requirements, such as inverting HDLC data. The default value for T1 is 'dsx1JBZS' and for E1 is 'dsx1HDB3'. This field is not applicable for FRSM-VHS cards and is set to notUsed(5).")


class _LineLength_Type(Integer32):
    """Custom type lineLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16)
        )
    )
    namedValues = NamedValues(
        *(("lineLength0To110Feet", 1),
          ("lineLength110To220Feet", 2),
          ("lineLength220To330Feet", 3),
          ("lineLength330To440Feet", 4),
          ("lineLength440To550Feet", 5),
          ("lineLength550To660Feet", 6),
          ("lineLength660FeetPlus", 7),
          ("lineLength-75-Ohm", 8),
          ("lineLength-120-Ohm", 9),
          ("lineLength0To131Feet", 10),
          ("lineLength131To262Feet", 11),
          ("lineLength262To393Feet", 12),
          ("lineLength393To524Feet", 13),
          ("lineLength524To655Feet", 14),
          ("lineLength655FeetPlus", 15),
          ("notRequired", 16))
    )


_LineLength_Type.__name__ = "Integer32"
_LineLength_Object = MibTableColumn
lineLength = _LineLength_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 6),
    _LineLength_Type()
)
lineLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineLength.setStatus("current")
if mibBuilder.loadTexts:
    lineLength.setDescription("This is not a standard RFC 1407 DS1 variable, it is specific to BASIS implementation. It specifies the line length: 1 - 0 to 110 ft (T1 line only) 2 - 110 to 220 ft (T1 line only) 3 - 220 to 330 ft (T1 line only) 4 - 330 to 440 ft (T1 line only) 5 - 440 to 550 ft (T1 line only) 6 - 550 to 660 ft (T1 line only) 7 - greater than 660 ft (T1 line only) 8 - 75 ohms (E1 line only (BNC)) 9 - 120 ohms (E1 line only (DB-15)) The default value for T1 is 1, for E1, if the connector type is DB15 then the default is 9, if BNC, it's 8. For FRSM-2CT3, the line length of DS1 has no meaning as there are no physical DS1 lines. So, for this card, the value is set to notRequired (16). ")


class _LineXmtClockSource_Type(Integer32):
    """Custom type lineXmtClockSource based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("loopTiming", 1),
          ("localTiming", 2))
    )


_LineXmtClockSource_Type.__name__ = "Integer32"
_LineXmtClockSource_Object = MibTableColumn
lineXmtClockSource = _LineXmtClockSource_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 7),
    _LineXmtClockSource_Type()
)
lineXmtClockSource.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineXmtClockSource.setStatus("current")
if mibBuilder.loadTexts:
    lineXmtClockSource.setDescription("The source of Transmit Clock. loopTiming(1): indicates that the recovered receive clock is used as the transmit clock. localTiming(2): indicates that a local clock source is used.")


class _LineLoopbackCommand_Type(Integer32):
    """Custom type lineLoopbackCommand based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("dsx1NoLoop", 1),
          ("dsx1RemoteLoop", 2),
          ("dsx1LocalLoop", 3),
          ("dsx1PayloadLoop", 4))
    )


_LineLoopbackCommand_Type.__name__ = "Integer32"
_LineLoopbackCommand_Object = MibTableColumn
lineLoopbackCommand = _LineLoopbackCommand_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 8),
    _LineLoopbackCommand_Type()
)
lineLoopbackCommand.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineLoopbackCommand.setStatus("current")
if mibBuilder.loadTexts:
    lineLoopbackCommand.setDescription("This variable represents the loopback confi- guration of the DS1 interface. Agents support- ing read/write access should return badValue in response to a requested loopback state that the interface does not support. The values mean: dsx1NoLoop Not in the loopback state. A device that is not capable of performing a loopback on the interface shall always return this as it's value. dsx1RemoteLoop The received signal at this interface is looped through the device. Typically the received signal is looped back for retransmission after it has passed through the device's framing function. dsx1LocalLoop The local data is looped back dsx1PayloadLoop This will loop only the payload and not framing/sync bit. ")


class _LineSendCode_Type(Integer32):
    """Custom type lineSendCode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("dsx1SendNoCode", 1),
          ("dsx1SendLineCode", 2),
          ("dsx1SendPayloadCode", 3),
          ("dsx1SendResetCode", 4))
    )


_LineSendCode_Type.__name__ = "Integer32"
_LineSendCode_Object = MibTableColumn
lineSendCode = _LineSendCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 9),
    _LineSendCode_Type()
)
lineSendCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineSendCode.setStatus("current")
if mibBuilder.loadTexts:
    lineSendCode.setDescription("This variable indicates what type of code is being sent across the DS1 interface by the dev- ice. The values mean: dsx1SendNoCode sending looped or normal data dsx1SendLineCode sending a request for a line loopback dsx1SendPayloadCode sending a request for a payload loopback dsx1SendResetCode sending a loopback termination request ")


class _LineUsedTimeslotsBitMap_Type(Integer32):
    """Custom type lineUsedTimeslotsBitMap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_LineUsedTimeslotsBitMap_Type.__name__ = "Integer32"
_LineUsedTimeslotsBitMap_Object = MibTableColumn
lineUsedTimeslotsBitMap = _LineUsedTimeslotsBitMap_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 10),
    _LineUsedTimeslotsBitMap_Type()
)
lineUsedTimeslotsBitMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineUsedTimeslotsBitMap.setStatus("current")
if mibBuilder.loadTexts:
    lineUsedTimeslotsBitMap.setDescription("Bit map of used DS0 for this line.")


class _LineLoopbackCodeDetection_Type(Integer32):
    """Custom type lineLoopbackCodeDetection based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("codeDetectDisabled", 1),
          ("codeDetectEnabled", 2))
    )


_LineLoopbackCodeDetection_Type.__name__ = "Integer32"
_LineLoopbackCodeDetection_Object = MibTableColumn
lineLoopbackCodeDetection = _LineLoopbackCodeDetection_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 11),
    _LineLoopbackCodeDetection_Type()
)
lineLoopbackCodeDetection.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineLoopbackCodeDetection.setStatus("current")
if mibBuilder.loadTexts:
    lineLoopbackCodeDetection.setDescription("Enable detection of line Loopback Codes ")


class _LineBERTEnable_Type(Integer32):
    """Custom type lineBERTEnable based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enable", 2))
    )


_LineBERTEnable_Type.__name__ = "Integer32"
_LineBERTEnable_Object = MibTableColumn
lineBERTEnable = _LineBERTEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 12),
    _LineBERTEnable_Type()
)
lineBERTEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineBERTEnable.setStatus("current")
if mibBuilder.loadTexts:
    lineBERTEnable.setDescription("This variable enables Bit Error Rate Testing(BERT).")


class _LineBERTPattern_Type(Integer32):
    """Custom type lineBERTPattern based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("allZeros", 1),
          ("allOnes", 2),
          ("alternateONeZero", 3),
          ("doubleOneZero", 4),
          ("userOneWords", 5),
          ("userTwoWords", 6),
          ("userThreeWords", 7),
          ("userFourWords", 8),
          ("fifteenBit", 9),
          ("twentyBit", 10),
          ("twentyBitQRSS", 11),
          ("twentythreeBit", 12))
    )


_LineBERTPattern_Type.__name__ = "Integer32"
_LineBERTPattern_Object = MibTableColumn
lineBERTPattern = _LineBERTPattern_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 13),
    _LineBERTPattern_Type()
)
lineBERTPattern.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineBERTPattern.setStatus("current")
if mibBuilder.loadTexts:
    lineBERTPattern.setDescription("This variable determines BERT pattern to transmit ")


class _LineBERTResult_Type(Integer32):
    """Custom type lineBERTResult based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("failed", 1),
          ("passed", 2))
    )


_LineBERTResult_Type.__name__ = "Integer32"
_LineBERTResult_Object = MibTableColumn
lineBERTResult = _LineBERTResult_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 14),
    _LineBERTResult_Type()
)
lineBERTResult.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineBERTResult.setStatus("current")
if mibBuilder.loadTexts:
    lineBERTResult.setDescription("This shows the result of the BERT.")


class _BERTResultClrButton_Type(Integer32):
    """Custom type bERTResultClrButton based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noaction", 1),
          ("clear", 2))
    )


_BERTResultClrButton_Type.__name__ = "Integer32"
_BERTResultClrButton_Object = MibTableColumn
bERTResultClrButton = _BERTResultClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 1, 1, 15),
    _BERTResultClrButton_Type()
)
bERTResultClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bERTResultClrButton.setStatus("current")
if mibBuilder.loadTexts:
    bERTResultClrButton.setDescription("This clears the result of the BERT.")


class _LineNumofValidEntries_Type(Integer32):
    """Custom type lineNumofValidEntries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_LineNumofValidEntries_Type.__name__ = "Integer32"
_LineNumofValidEntries_Object = MibScalar
lineNumofValidEntries = _LineNumofValidEntries_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 1, 2),
    _LineNumofValidEntries_Type()
)
lineNumofValidEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineNumofValidEntries.setStatus("current")
if mibBuilder.loadTexts:
    lineNumofValidEntries.setDescription("The number of DS1 configuration entries (regardless of their current configuration) in the dsx1CnfGrpTable.")
_Dsx1AlmCnfGrp_ObjectIdentity = ObjectIdentity
dsx1AlmCnfGrp = _Dsx1AlmCnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2)
)
_Dsx1AlmCnfGrpTable_Object = MibTable
dsx1AlmCnfGrpTable = _Dsx1AlmCnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1)
)
if mibBuilder.loadTexts:
    dsx1AlmCnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1AlmCnfGrpTable.setDescription("The DS1 interface alarm configuration table. ")
_Dsx1AlmCnfGrpEntry_Object = MibTableRow
dsx1AlmCnfGrpEntry = _Dsx1AlmCnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1)
)
dsx1AlmCnfGrpEntry.setIndexNames(
    (0, "CISCO-MGX82XX-DSX1-MIB", "almCnfLineNum"),
)
if mibBuilder.loadTexts:
    dsx1AlmCnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1AlmCnfGrpEntry.setDescription("An entry in the DS1 Alarm Configuration table.")


class _AlmCnfLineNum_Type(Integer32):
    """Custom type almCnfLineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_AlmCnfLineNum_Type.__name__ = "Integer32"
_AlmCnfLineNum_Object = MibTableColumn
almCnfLineNum = _AlmCnfLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 1),
    _AlmCnfLineNum_Type()
)
almCnfLineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    almCnfLineNum.setStatus("current")
if mibBuilder.loadTexts:
    almCnfLineNum.setDescription("This object identifies the DS1/E1 interface. The value for this object must be same as the value of lineNum from dsx1CnfGrpTable.")


class _RedSeverity_Type(Integer32):
    """Custom type redSeverity based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("minor", 1),
          ("major", 2))
    )


_RedSeverity_Type.__name__ = "Integer32"
_RedSeverity_Object = MibTableColumn
redSeverity = _RedSeverity_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 2),
    _RedSeverity_Type()
)
redSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    redSeverity.setStatus("current")
if mibBuilder.loadTexts:
    redSeverity.setDescription("This variable is used to setup the severity of RED alarm. So when RED alarm is detected by the card, an alarm with appropriate severity status will be sent.")


class _RAISeverity_Type(Integer32):
    """Custom type rAISeverity based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("minor", 1),
          ("major", 2))
    )


_RAISeverity_Type.__name__ = "Integer32"
_RAISeverity_Object = MibTableColumn
rAISeverity = _RAISeverity_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 3),
    _RAISeverity_Type()
)
rAISeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rAISeverity.setStatus("current")
if mibBuilder.loadTexts:
    rAISeverity.setDescription("This variable is used to setup the severity of RAI alarm. So when LOS alarm is detected the card, an alarm with appropriate severity status will be sent.")


class _NEAlarmUpCount_Type(Integer32):
    """Custom type nEAlarmUpCount based on Integer32"""
    defaultValue = 6

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_NEAlarmUpCount_Type.__name__ = "Integer32"
_NEAlarmUpCount_Object = MibTableColumn
nEAlarmUpCount = _NEAlarmUpCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 4),
    _NEAlarmUpCount_Type()
)
nEAlarmUpCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    nEAlarmUpCount.setStatus("current")
if mibBuilder.loadTexts:
    nEAlarmUpCount.setDescription("This parameter specifies the integration counter, the local alarms are LOS and LOF. Default value is 6 and update counter every 10 ms to reach the threshold set in threshold object. This is the up counter.")


class _NEAlarmDownCount_Type(Integer32):
    """Custom type nEAlarmDownCount based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_NEAlarmDownCount_Type.__name__ = "Integer32"
_NEAlarmDownCount_Object = MibTableColumn
nEAlarmDownCount = _NEAlarmDownCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 5),
    _NEAlarmDownCount_Type()
)
nEAlarmDownCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    nEAlarmDownCount.setStatus("current")
if mibBuilder.loadTexts:
    nEAlarmDownCount.setDescription("This parameter specifies the integration counter, the Near-End alarms are LOS and LOF. Default value is 1 and update counter every 10 ms to reach 0. This is the down counter.")


class _NEAlarmThreshold_Type(Integer32):
    """Custom type nEAlarmThreshold based on Integer32"""
    defaultValue = 1500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_NEAlarmThreshold_Type.__name__ = "Integer32"
_NEAlarmThreshold_Object = MibTableColumn
nEAlarmThreshold = _NEAlarmThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 6),
    _NEAlarmThreshold_Type()
)
nEAlarmThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    nEAlarmThreshold.setStatus("current")
if mibBuilder.loadTexts:
    nEAlarmThreshold.setDescription("The value set in this object determines the value to declare Near-End alarm. A count of 1500 gives 2.5 sec to declare LOS with an up count value of 6.")


class _FEAlarmUpCount_Type(Integer32):
    """Custom type fEAlarmUpCount based on Integer32"""
    defaultValue = 6

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_FEAlarmUpCount_Type.__name__ = "Integer32"
_FEAlarmUpCount_Object = MibTableColumn
fEAlarmUpCount = _FEAlarmUpCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 7),
    _FEAlarmUpCount_Type()
)
fEAlarmUpCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fEAlarmUpCount.setStatus("current")
if mibBuilder.loadTexts:
    fEAlarmUpCount.setDescription("This parameter specifies the integration counter, the Far-End alarms are AIS and YEL. Default value is 6 and update counter 10 ms to reach the threshold set in threshold object. This is the up counter.")


class _FEAlarmDownCount_Type(Integer32):
    """Custom type fEAlarmDownCount based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_FEAlarmDownCount_Type.__name__ = "Integer32"
_FEAlarmDownCount_Object = MibTableColumn
fEAlarmDownCount = _FEAlarmDownCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 8),
    _FEAlarmDownCount_Type()
)
fEAlarmDownCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fEAlarmDownCount.setStatus("current")
if mibBuilder.loadTexts:
    fEAlarmDownCount.setDescription("This parameter specifies the integration counter, the Far-End alarms are AIS and YEL. Default value is 1 and update counter every 10 ms to reach 0. This is the down counter.")


class _FEAlarmThreshold_Type(Integer32):
    """Custom type fEAlarmThreshold based on Integer32"""
    defaultValue = 1500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_FEAlarmThreshold_Type.__name__ = "Integer32"
_FEAlarmThreshold_Object = MibTableColumn
fEAlarmThreshold = _FEAlarmThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 9),
    _FEAlarmThreshold_Type()
)
fEAlarmThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    fEAlarmThreshold.setStatus("current")
if mibBuilder.loadTexts:
    fEAlarmThreshold.setDescription("The value set in this object determines the value to declare Far-End alarm. A count of 1500 gives 2.5 secs to declare LOS with an up count value of 6.")


class _StatisticalAlarmSeverity_Type(Integer32):
    """Custom type statisticalAlarmSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("minor", 1),
          ("major", 2),
          ("inhibit", 3))
    )


_StatisticalAlarmSeverity_Type.__name__ = "Integer32"
_StatisticalAlarmSeverity_Object = MibTableColumn
statisticalAlarmSeverity = _StatisticalAlarmSeverity_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 10),
    _StatisticalAlarmSeverity_Type()
)
statisticalAlarmSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    statisticalAlarmSeverity.setStatus("current")
if mibBuilder.loadTexts:
    statisticalAlarmSeverity.setDescription("This variable is used to setup the severity of Statistical alarm. So when any statistical alarm is detected by the card, an alarm with appropriate severity status will be sent.")


class _LCV15MinThreshold_Type(Integer32):
    """Custom type lCV15MinThreshold based on Integer32"""
    defaultValue = 14

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_LCV15MinThreshold_Type.__name__ = "Integer32"
_LCV15MinThreshold_Object = MibTableColumn
lCV15MinThreshold = _LCV15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 11),
    _LCV15MinThreshold_Type()
)
lCV15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lCV15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    lCV15MinThreshold.setDescription("Code Violation - is the occurrence of a received CRC-6 code that is not identical to the corresponding locally. calculated code. The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _LCV24HrThreshold_Type(Integer32):
    """Custom type lCV24HrThreshold based on Integer32"""
    defaultValue = 134

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_LCV24HrThreshold_Type.__name__ = "Integer32"
_LCV24HrThreshold_Object = MibTableColumn
lCV24HrThreshold = _LCV24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 12),
    _LCV24HrThreshold_Type()
)
lCV24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lCV24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    lCV24HrThreshold.setDescription("Code Violation - is the occurence of a received CRC-6 code that is not identical to the corresponding locally. The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")


class _LES15MinThreshold_Type(Integer32):
    """Custom type lES15MinThreshold based on Integer32"""
    defaultValue = 12

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_LES15MinThreshold_Type.__name__ = "Integer32"
_LES15MinThreshold_Object = MibTableColumn
lES15MinThreshold = _LES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 13),
    _LES15MinThreshold_Type()
)
lES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    lES15MinThreshold.setDescription("Errored Second - is any second with at least one code violation. The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _LES24HrThreshold_Type(Integer32):
    """Custom type lES24HrThreshold based on Integer32"""
    defaultValue = 121

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_LES24HrThreshold_Type.__name__ = "Integer32"
_LES24HrThreshold_Object = MibTableColumn
lES24HrThreshold = _LES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 14),
    _LES24HrThreshold_Type()
)
lES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    lES24HrThreshold.setDescription("Errored Second - is any second with at least one code violation. The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")


class _LSES15MinThreshold_Type(Integer32):
    """Custom type lSES15MinThreshold based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_LSES15MinThreshold_Type.__name__ = "Integer32"
_LSES15MinThreshold_Object = MibTableColumn
lSES15MinThreshold = _LSES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 15),
    _LSES15MinThreshold_Type()
)
lSES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lSES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    lSES15MinThreshold.setDescription("Severely Errored Second - is any second with 15 or more code violations. The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _LSES24HrThreshold_Type(Integer32):
    """Custom type lSES24HrThreshold based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_LSES24HrThreshold_Type.__name__ = "Integer32"
_LSES24HrThreshold_Object = MibTableColumn
lSES24HrThreshold = _LSES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 16),
    _LSES24HrThreshold_Type()
)
lSES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lSES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    lSES24HrThreshold.setDescription("Severely Errored Second - is any second with 15 or more code violations. The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")


class _CRC15MinThreshold_Type(Integer32):
    """Custom type cRC15MinThreshold based on Integer32"""
    defaultValue = 14

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CRC15MinThreshold_Type.__name__ = "Integer32"
_CRC15MinThreshold_Object = MibTableColumn
cRC15MinThreshold = _CRC15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 17),
    _CRC15MinThreshold_Type()
)
cRC15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRC15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cRC15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _CRC24HrThreshold_Type(Integer32):
    """Custom type cRC24HrThreshold based on Integer32"""
    defaultValue = 134

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CRC24HrThreshold_Type.__name__ = "Integer32"
_CRC24HrThreshold_Object = MibTableColumn
cRC24HrThreshold = _CRC24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 18),
    _CRC24HrThreshold_Type()
)
cRC24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRC24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cRC24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")


class _CRCES15MinThreshold_Type(Integer32):
    """Custom type cRCES15MinThreshold based on Integer32"""
    defaultValue = 12

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CRCES15MinThreshold_Type.__name__ = "Integer32"
_CRCES15MinThreshold_Object = MibTableColumn
cRCES15MinThreshold = _CRCES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 19),
    _CRCES15MinThreshold_Type()
)
cRCES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRCES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cRCES15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _CRCES24HrThreshold_Type(Integer32):
    """Custom type cRCES24HrThreshold based on Integer32"""
    defaultValue = 121

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CRCES24HrThreshold_Type.__name__ = "Integer32"
_CRCES24HrThreshold_Object = MibTableColumn
cRCES24HrThreshold = _CRCES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 20),
    _CRCES24HrThreshold_Type()
)
cRCES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRCES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cRCES24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")


class _CRCSES15MinThreshold_Type(Integer32):
    """Custom type cRCSES15MinThreshold based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CRCSES15MinThreshold_Type.__name__ = "Integer32"
_CRCSES15MinThreshold_Object = MibTableColumn
cRCSES15MinThreshold = _CRCSES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 21),
    _CRCSES15MinThreshold_Type()
)
cRCSES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRCSES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cRCSES15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _CRCSES24HrThreshold_Type(Integer32):
    """Custom type cRCSES24HrThreshold based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CRCSES24HrThreshold_Type.__name__ = "Integer32"
_CRCSES24HrThreshold_Object = MibTableColumn
cRCSES24HrThreshold = _CRCSES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 22),
    _CRCSES24HrThreshold_Type()
)
cRCSES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRCSES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cRCSES24HrThreshold.setDescription("The value set in this object determines the value when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")


class _SEFS15MinThreshold_Type(Integer32):
    """Custom type sEFS15MinThreshold based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_SEFS15MinThreshold_Type.__name__ = "Integer32"
_SEFS15MinThreshold_Object = MibTableColumn
sEFS15MinThreshold = _SEFS15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 23),
    _SEFS15MinThreshold_Type()
)
sEFS15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sEFS15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    sEFS15MinThreshold.setDescription("Severely Errored Framing Second - is a count of one-second intervals containing one or more SEF events. The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _SEFS24HrThreshold_Type(Integer32):
    """Custom type sEFS24HrThreshold based on Integer32"""
    defaultValue = 17

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_SEFS24HrThreshold_Type.__name__ = "Integer32"
_SEFS24HrThreshold_Object = MibTableColumn
sEFS24HrThreshold = _SEFS24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 24),
    _SEFS24HrThreshold_Type()
)
sEFS24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sEFS24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    sEFS24HrThreshold.setDescription("Severely Errored Framing Second - is a count of one-second intervals containing one or more SEF events. The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")


class _AISS15MinThreshold_Type(Integer32):
    """Custom type aISS15MinThreshold based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AISS15MinThreshold_Type.__name__ = "Integer32"
_AISS15MinThreshold_Object = MibTableColumn
aISS15MinThreshold = _AISS15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 25),
    _AISS15MinThreshold_Type()
)
aISS15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    aISS15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    aISS15MinThreshold.setDescription("Alarm Indication Signal Second - is a count of one-second intervals containing one or more incoming AIS. The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _AISS24HrThreshold_Type(Integer32):
    """Custom type aISS24HrThreshold based on Integer32"""
    defaultValue = 17

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AISS24HrThreshold_Type.__name__ = "Integer32"
_AISS24HrThreshold_Object = MibTableColumn
aISS24HrThreshold = _AISS24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 26),
    _AISS24HrThreshold_Type()
)
aISS24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    aISS24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    aISS24HrThreshold.setDescription("Alarm Indication Signal Second - is a count of one-second intervals containing one or more incoming AIS. The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")


class _UAS15MinThreshold_Type(Integer32):
    """Custom type uAS15MinThreshold based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_UAS15MinThreshold_Type.__name__ = "Integer32"
_UAS15MinThreshold_Object = MibTableColumn
uAS15MinThreshold = _UAS15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 27),
    _UAS15MinThreshold_Type()
)
uAS15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    uAS15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    uAS15MinThreshold.setDescription("Unavailable Second - is a count of seconds during which the DS1 Layer service is unavailable. The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _UAS24HrThreshold_Type(Integer32):
    """Custom type uAS24HrThreshold based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_UAS24HrThreshold_Type.__name__ = "Integer32"
_UAS24HrThreshold_Object = MibTableColumn
uAS24HrThreshold = _UAS24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 2, 1, 1, 28),
    _UAS24HrThreshold_Type()
)
uAS24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    uAS24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    uAS24HrThreshold.setDescription("Unavailable Second - is a count of seconds during which the DS1 Layer service is unavailable. The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")
_Dsx1AlmGrp_ObjectIdentity = ObjectIdentity
dsx1AlmGrp = _Dsx1AlmGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3)
)
_Dsx1AlmGrpTable_Object = MibTable
dsx1AlmGrpTable = _Dsx1AlmGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1)
)
if mibBuilder.loadTexts:
    dsx1AlmGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1AlmGrpTable.setDescription("The DS1 interface alarm configuration table.")
_Dsx1AlmGrpEntry_Object = MibTableRow
dsx1AlmGrpEntry = _Dsx1AlmGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1)
)
dsx1AlmGrpEntry.setIndexNames(
    (0, "CISCO-MGX82XX-DSX1-MIB", "almLineNum"),
)
if mibBuilder.loadTexts:
    dsx1AlmGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1AlmGrpEntry.setDescription("An entry in the DS1 Alarm table. Each entry represents the current, 15 minute and 24 Hour bucket intervals for different performance parameters.")


class _AlmLineNum_Type(Integer32):
    """Custom type almLineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_AlmLineNum_Type.__name__ = "Integer32"
_AlmLineNum_Object = MibTableColumn
almLineNum = _AlmLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 1),
    _AlmLineNum_Type()
)
almLineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    almLineNum.setStatus("current")
if mibBuilder.loadTexts:
    almLineNum.setDescription("This object identifies the DS1/E1 interface. The value for this object must be same as the value of lineNum from dsx1CnfGrpTable.")


class _LineAlarmState_Type(Integer32):
    """Custom type lineAlarmState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_LineAlarmState_Type.__name__ = "Integer32"
_LineAlarmState_Object = MibTableColumn
lineAlarmState = _LineAlarmState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 2),
    _LineAlarmState_Type()
)
lineAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    lineAlarmState.setDescription("This variable is a bitmap of the DSX1 Line Alarms. A value of zero indicates no alarms. Itemized below are the individual bits: BitPosition Alarm ----------- ----- 0 Receiving RAI 1 Transmitting RAI 2 Receiving AIS 3 Transmitting AIS 4 Receiving OOF 5 Receiving LOS 6 Near End Local Loopback in effect 7 Near End Remote Loopback in effect 8 Near End Remote Payload Loopback 9 Receiving CRC MF OOF (E1) 10 Receiving Sig MF OOF (E1) 11 Receiving MF RAI (E1) 12 Receiving MF AIS (E1) 13 BERT in effect 14 Far End Remote Loopback in effect 15 Detected Near End Remote Loopback in effect")


class _LineStatisticalAlarmState_Type(Integer32):
    """Custom type lineStatisticalAlarmState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_LineStatisticalAlarmState_Type.__name__ = "Integer32"
_LineStatisticalAlarmState_Object = MibTableColumn
lineStatisticalAlarmState = _LineStatisticalAlarmState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 3),
    _LineStatisticalAlarmState_Type()
)
lineStatisticalAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineStatisticalAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    lineStatisticalAlarmState.setDescription("This variable is a bitmap of the DSX1 Line Statistical Alarms. A value of zero indicates no alarms. Itemized below are the individual alarm bits: BitPosition Alarm ----------- ----- 0 LCV 15 minute threshold exceeded 1 LCV 24 hour threshold exceeded 2 LES 15 minute threshold exceeded 3 LES 24 hour threshold exceeded 4 LSES 15 minute threshold exceeded 5 LSES 24 hour threshold exceeded 6 CRC 15 minute threshold exceeded 7 CRC 24 hour threshold exceeded 8 CRCES 15 minute threshold exceeded 9 CRCES 24 hour threshold exceeded 10 CRCSES 15 minute threshold exceeded 11 CRCSES 24 hour threshold exceeded 12 SEFS 15 minute threshold exceeded 13 SEFS 24 hour threshold exceeded 14 AISS 15 minute threshold exceeded 15 AISS 24 hour threshold exceeded 16 UAS 15 minute threshold exceeded 17 UAS 24 hour threshold exceeded.")
_LCVCurrent_Type = Counter32
_LCVCurrent_Object = MibTableColumn
lCVCurrent = _LCVCurrent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 4),
    _LCVCurrent_Type()
)
lCVCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lCVCurrent.setStatus("current")
if mibBuilder.loadTexts:
    lCVCurrent.setDescription("This counter counts the number of Line code violations encountered by the interface.")
_LCV15MinBucket_Type = Counter32
_LCV15MinBucket_Object = MibTableColumn
lCV15MinBucket = _LCV15MinBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 5),
    _LCV15MinBucket_Type()
)
lCV15MinBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lCV15MinBucket.setStatus("current")
if mibBuilder.loadTexts:
    lCV15MinBucket.setDescription("The counter associated with the number of Line code violations in the last 15 minute period encountered by the interface.")
_LCV24HrBucket_Type = Counter32
_LCV24HrBucket_Object = MibTableColumn
lCV24HrBucket = _LCV24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 6),
    _LCV24HrBucket_Type()
)
lCV24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lCV24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    lCV24HrBucket.setDescription("The counter associated with the number of Line code violations in the last 24 hour period encountered by the interface.")
_LESCurrent_Type = Counter32
_LESCurrent_Object = MibTableColumn
lESCurrent = _LESCurrent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 7),
    _LESCurrent_Type()
)
lESCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lESCurrent.setStatus("current")
if mibBuilder.loadTexts:
    lESCurrent.setDescription("This counter counts the number of Line code violations Errored Seconds encountered by the interface.")
_LES15MinBucket_Type = Counter32
_LES15MinBucket_Object = MibTableColumn
lES15MinBucket = _LES15MinBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 8),
    _LES15MinBucket_Type()
)
lES15MinBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lES15MinBucket.setStatus("current")
if mibBuilder.loadTexts:
    lES15MinBucket.setDescription("This counter counts the number of Line code violations Errored Seconds in the last 15 minutes encountered by the interface.")
_LES24HrBucket_Type = Counter32
_LES24HrBucket_Object = MibTableColumn
lES24HrBucket = _LES24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 9),
    _LES24HrBucket_Type()
)
lES24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lES24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    lES24HrBucket.setDescription("This counter counts the number of Line code violations Errored Seconds in the last 24 hours encountered by the interface.")
_LSESCurrent_Type = Counter32
_LSESCurrent_Object = MibTableColumn
lSESCurrent = _LSESCurrent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 10),
    _LSESCurrent_Type()
)
lSESCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lSESCurrent.setStatus("current")
if mibBuilder.loadTexts:
    lSESCurrent.setDescription("This counter counts the number of Line code violations Severely Errored Seconds encountered by the interface.")
_LSES15MinBucket_Type = Counter32
_LSES15MinBucket_Object = MibTableColumn
lSES15MinBucket = _LSES15MinBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 11),
    _LSES15MinBucket_Type()
)
lSES15MinBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lSES15MinBucket.setStatus("current")
if mibBuilder.loadTexts:
    lSES15MinBucket.setDescription("This counter counts the number of LCV Severely Errored Seconds in the last 15 minutes encountered by the interface.")
_LSES24HrBucket_Type = Counter32
_LSES24HrBucket_Object = MibTableColumn
lSES24HrBucket = _LSES24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 12),
    _LSES24HrBucket_Type()
)
lSES24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lSES24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    lSES24HrBucket.setDescription("This counter counts the number of LCV Severely Errored Seconds in the last 24 hours encountered by the interface.")
_CRCCurrent_Type = Counter32
_CRCCurrent_Object = MibTableColumn
cRCCurrent = _CRCCurrent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 13),
    _CRCCurrent_Type()
)
cRCCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRCCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cRCCurrent.setDescription("This counter counts the number of P Bit code violations encountered by the interface.")
_CRC15MinBucket_Type = Counter32
_CRC15MinBucket_Object = MibTableColumn
cRC15MinBucket = _CRC15MinBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 14),
    _CRC15MinBucket_Type()
)
cRC15MinBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRC15MinBucket.setStatus("current")
if mibBuilder.loadTexts:
    cRC15MinBucket.setDescription("This counter counts the number of P Bit code violations in the last 15 minutes encountered by the interface.")
_CRC24HrBucket_Type = Counter32
_CRC24HrBucket_Object = MibTableColumn
cRC24HrBucket = _CRC24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 15),
    _CRC24HrBucket_Type()
)
cRC24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRC24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    cRC24HrBucket.setDescription("This counter counts the number of P Bit code violations in the last 24 hours encountered by the interface.")
_CRCESCurrent_Type = Counter32
_CRCESCurrent_Object = MibTableColumn
cRCESCurrent = _CRCESCurrent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 16),
    _CRCESCurrent_Type()
)
cRCESCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRCESCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cRCESCurrent.setDescription("This counter counts the number of PCV Errored Seconds encountered by the interface.")
_CRCES15MinBucket_Type = Counter32
_CRCES15MinBucket_Object = MibTableColumn
cRCES15MinBucket = _CRCES15MinBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 17),
    _CRCES15MinBucket_Type()
)
cRCES15MinBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRCES15MinBucket.setStatus("current")
if mibBuilder.loadTexts:
    cRCES15MinBucket.setDescription("This counter counts the number of PCV Errored Seconds in the last 15 minutes encountered by the interface.")
_CRCES24HrBucket_Type = Counter32
_CRCES24HrBucket_Object = MibTableColumn
cRCES24HrBucket = _CRCES24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 18),
    _CRCES24HrBucket_Type()
)
cRCES24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRCES24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    cRCES24HrBucket.setDescription("This counter counts the number of PCV Errored Seconds in the last 24 hours encountered by the interface.")
_CRCSESCurrent_Type = Counter32
_CRCSESCurrent_Object = MibTableColumn
cRCSESCurrent = _CRCSESCurrent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 19),
    _CRCSESCurrent_Type()
)
cRCSESCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRCSESCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cRCSESCurrent.setDescription("This counter counts the number of P Bit code violations Severely Errored Seconds encountered by the interface.")
_CRCSES15MinBucket_Type = Counter32
_CRCSES15MinBucket_Object = MibTableColumn
cRCSES15MinBucket = _CRCSES15MinBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 20),
    _CRCSES15MinBucket_Type()
)
cRCSES15MinBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRCSES15MinBucket.setStatus("current")
if mibBuilder.loadTexts:
    cRCSES15MinBucket.setDescription("This counter counts the number of PCV Severely Errored Seconds in the last 15 minutes encountered by the interface.")
_CRCSES24HrBucket_Type = Counter32
_CRCSES24HrBucket_Object = MibTableColumn
cRCSES24HrBucket = _CRCSES24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 21),
    _CRCSES24HrBucket_Type()
)
cRCSES24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRCSES24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    cRCSES24HrBucket.setDescription("This counter counts the number of PCV Severely Errored Seconds in the last 24 hours encountered by the interface.")
_SEFSCurrent_Type = Counter32
_SEFSCurrent_Object = MibTableColumn
sEFSCurrent = _SEFSCurrent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 22),
    _SEFSCurrent_Type()
)
sEFSCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sEFSCurrent.setStatus("current")
if mibBuilder.loadTexts:
    sEFSCurrent.setDescription("This counter counts the number of Severely Errored Framing Seconds encountered by the interface.")
_SEFS15MinBucket_Type = Counter32
_SEFS15MinBucket_Object = MibTableColumn
sEFS15MinBucket = _SEFS15MinBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 23),
    _SEFS15MinBucket_Type()
)
sEFS15MinBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sEFS15MinBucket.setStatus("current")
if mibBuilder.loadTexts:
    sEFS15MinBucket.setDescription("This counter counts the number of Severely Errored Framing Seconds in the last 15 minutes encountered by the interface.")
_SEFS24HrBucket_Type = Counter32
_SEFS24HrBucket_Object = MibTableColumn
sEFS24HrBucket = _SEFS24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 24),
    _SEFS24HrBucket_Type()
)
sEFS24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sEFS24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    sEFS24HrBucket.setDescription("This counter counts the number of Severely Errored Framing Seconds in the last 24 hours encountered by the interface.")
_AISSCurrent_Type = Counter32
_AISSCurrent_Object = MibTableColumn
aISSCurrent = _AISSCurrent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 25),
    _AISSCurrent_Type()
)
aISSCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    aISSCurrent.setStatus("current")
if mibBuilder.loadTexts:
    aISSCurrent.setDescription("This counter counts the number of AIS Severely Errored Seconds encountered by the interface.")
_AISS15MinBucket_Type = Counter32
_AISS15MinBucket_Object = MibTableColumn
aISS15MinBucket = _AISS15MinBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 26),
    _AISS15MinBucket_Type()
)
aISS15MinBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    aISS15MinBucket.setStatus("current")
if mibBuilder.loadTexts:
    aISS15MinBucket.setDescription("This counter counts the number of AIS Severely Errored Seconds in the last 15 minutes encountered by the interface.")
_AISS24HrBucket_Type = Counter32
_AISS24HrBucket_Object = MibTableColumn
aISS24HrBucket = _AISS24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 27),
    _AISS24HrBucket_Type()
)
aISS24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    aISS24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    aISS24HrBucket.setDescription("This counter counts the number of AIS Severely Errored Seconds in the last 24 hours encountered by the interface.")
_UASCurrent_Type = Counter32
_UASCurrent_Object = MibTableColumn
uASCurrent = _UASCurrent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 28),
    _UASCurrent_Type()
)
uASCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    uASCurrent.setStatus("current")
if mibBuilder.loadTexts:
    uASCurrent.setDescription("This counter counts the number of Unavailable Seconds encountered by the interface.")
_UAS15MinBucket_Type = Counter32
_UAS15MinBucket_Object = MibTableColumn
uAS15MinBucket = _UAS15MinBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 29),
    _UAS15MinBucket_Type()
)
uAS15MinBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    uAS15MinBucket.setStatus("current")
if mibBuilder.loadTexts:
    uAS15MinBucket.setDescription("This counter counts the number of Unavailable Seconds in the last 15 minutes encountered by the interface.")
_UAS24HrBucket_Type = Counter32
_UAS24HrBucket_Object = MibTableColumn
uAS24HrBucket = _UAS24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 30),
    _UAS24HrBucket_Type()
)
uAS24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    uAS24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    uAS24HrBucket.setDescription("This counter counts the number of Unavailable Seconds in the last 24 hours encountered by the interface.")


class _PercentEFS_Type(Integer32):
    """Custom type percentEFS based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_PercentEFS_Type.__name__ = "Integer32"
_PercentEFS_Object = MibTableColumn
percentEFS = _PercentEFS_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 31),
    _PercentEFS_Type()
)
percentEFS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    percentEFS.setStatus("current")
if mibBuilder.loadTexts:
    percentEFS.setDescription("This counter counts the %LCV Error Free Seconds.")


class _AlarmClrButton_Type(Integer32):
    """Custom type alarmClrButton based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noaction", 1),
          ("clear", 2))
    )


_AlarmClrButton_Type.__name__ = "Integer32"
_AlarmClrButton_Object = MibTableColumn
alarmClrButton = _AlarmClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 1, 1, 32),
    _AlarmClrButton_Type()
)
alarmClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    alarmClrButton.setStatus("current")
if mibBuilder.loadTexts:
    alarmClrButton.setDescription("This variable is used to clear all the alarms for the line. 1 = No action 2 = Clear alarm ")
_Dsx1CntGrp_ObjectIdentity = ObjectIdentity
dsx1CntGrp = _Dsx1CntGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 4)
)
_Dsx1CntGrpTable_Object = MibTable
dsx1CntGrpTable = _Dsx1CntGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 4, 1)
)
if mibBuilder.loadTexts:
    dsx1CntGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CntGrpTable.setDescription("The DS1 Counter table. This table contains statistics since the system was up or last re-initialization.")
_Dsx1CntGrpEntry_Object = MibTableRow
dsx1CntGrpEntry = _Dsx1CntGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 4, 1, 1)
)
dsx1CntGrpEntry.setIndexNames(
    (0, "CISCO-MGX82XX-DSX1-MIB", "cntLineNum"),
)
if mibBuilder.loadTexts:
    dsx1CntGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CntGrpEntry.setDescription("An entry in the DS1 counter table.")


class _CntLineNum_Type(Integer32):
    """Custom type cntLineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CntLineNum_Type.__name__ = "Integer32"
_CntLineNum_Object = MibTableColumn
cntLineNum = _CntLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 4, 1, 1, 1),
    _CntLineNum_Type()
)
cntLineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntLineNum.setStatus("current")
if mibBuilder.loadTexts:
    cntLineNum.setDescription("This object identifies the DS1/E1 interface. The value for this object must be same as the value of lineNum from dsx1CnfGrpTable.")
_RcvLOSCount_Type = Counter32
_RcvLOSCount_Object = MibTableColumn
rcvLOSCount = _RcvLOSCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 4, 1, 1, 2),
    _RcvLOSCount_Type()
)
rcvLOSCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvLOSCount.setStatus("current")
if mibBuilder.loadTexts:
    rcvLOSCount.setDescription("The number of times the Loss of Signal was detected with or without integrating to LOS alarm.")
_RcvOOFCount_Type = Counter32
_RcvOOFCount_Object = MibTableColumn
rcvOOFCount = _RcvOOFCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 4, 1, 1, 3),
    _RcvOOFCount_Type()
)
rcvOOFCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvOOFCount.setStatus("current")
if mibBuilder.loadTexts:
    rcvOOFCount.setDescription("The number of times the Out of Frame was detected with or without integrating to OOF alarm.")
_RcvRAICount_Type = Counter32
_RcvRAICount_Object = MibTableColumn
rcvRAICount = _RcvRAICount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 4, 1, 1, 4),
    _RcvRAICount_Type()
)
rcvRAICount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvRAICount.setStatus("current")
if mibBuilder.loadTexts:
    rcvRAICount.setDescription("The number of times Yellow Alarms was detected with or without integrating to RAI alarm.")
_RcvFECount_Type = Counter32
_RcvFECount_Object = MibTableColumn
rcvFECount = _RcvFECount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 4, 1, 1, 5),
    _RcvFECount_Type()
)
rcvFECount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFECount.setStatus("current")
if mibBuilder.loadTexts:
    rcvFECount.setDescription("The number of Framing Pattern Errors encountered by a DS1 interface.")


class _CounterClearButton_Type(Integer32):
    """Custom type counterClearButton based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noaction", 1),
          ("clear", 2))
    )


_CounterClearButton_Type.__name__ = "Integer32"
_CounterClearButton_Object = MibTableColumn
counterClearButton = _CounterClearButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 4, 1, 1, 6),
    _CounterClearButton_Type()
)
counterClearButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    counterClearButton.setStatus("current")
if mibBuilder.loadTexts:
    counterClearButton.setDescription("This variable is used to clear all the counters.")
_CmDsx1MIBConformance_ObjectIdentity = ObjectIdentity
cmDsx1MIBConformance = _CmDsx1MIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 58, 2)
)
_CmDsx1MIBGroups_ObjectIdentity = ObjectIdentity
cmDsx1MIBGroups = _CmDsx1MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 58, 2, 1)
)
_CmDsx1MIBCompliances_ObjectIdentity = ObjectIdentity
cmDsx1MIBCompliances = _CmDsx1MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 58, 2, 2)
)

# Managed Objects groups

cmDsx1GeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 58, 2, 1, 1)
)
cmDsx1GeneralGroup.setObjects(
    ("CISCO-MGX82XX-DSX1-MIB", "lineNumofValidEntries")
)
if mibBuilder.loadTexts:
    cmDsx1GeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmDsx1GeneralGroup.setDescription("The collection of objects used for DS1/E1 interfaces.")

cmDsx1ConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 58, 2, 1, 2)
)
cmDsx1ConfGroup.setObjects(
      *(("CISCO-MGX82XX-DSX1-MIB", "lineNum"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineConnectorType"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineEnable"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineType"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineCoding"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineLength"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineXmtClockSource"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineLoopbackCommand"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineSendCode"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineLoopbackCodeDetection"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineUsedTimeslotsBitMap"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineBERTEnable"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineBERTPattern"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineBERTResult"),
        ("CISCO-MGX82XX-DSX1-MIB", "bERTResultClrButton"))
)
if mibBuilder.loadTexts:
    cmDsx1ConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmDsx1ConfGroup.setDescription("The collection of objects used for DS1/E1 interface configuration.")

cmDsx1CountGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 58, 2, 1, 3)
)
cmDsx1CountGroup.setObjects(
      *(("CISCO-MGX82XX-DSX1-MIB", "cntLineNum"),
        ("CISCO-MGX82XX-DSX1-MIB", "rcvLOSCount"),
        ("CISCO-MGX82XX-DSX1-MIB", "rcvOOFCount"),
        ("CISCO-MGX82XX-DSX1-MIB", "rcvRAICount"),
        ("CISCO-MGX82XX-DSX1-MIB", "rcvFECount"),
        ("CISCO-MGX82XX-DSX1-MIB", "counterClearButton"))
)
if mibBuilder.loadTexts:
    cmDsx1CountGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmDsx1CountGroup.setDescription("The collection of objects related to DS1/E1 statistics.")

cmDsx1AlarmConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 58, 2, 1, 4)
)
cmDsx1AlarmConfGroup.setObjects(
      *(("CISCO-MGX82XX-DSX1-MIB", "almCnfLineNum"),
        ("CISCO-MGX82XX-DSX1-MIB", "redSeverity"),
        ("CISCO-MGX82XX-DSX1-MIB", "rAISeverity"),
        ("CISCO-MGX82XX-DSX1-MIB", "nEAlarmUpCount"),
        ("CISCO-MGX82XX-DSX1-MIB", "nEAlarmDownCount"),
        ("CISCO-MGX82XX-DSX1-MIB", "nEAlarmThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "fEAlarmUpCount"),
        ("CISCO-MGX82XX-DSX1-MIB", "fEAlarmDownCount"),
        ("CISCO-MGX82XX-DSX1-MIB", "fEAlarmThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "statisticalAlarmSeverity"),
        ("CISCO-MGX82XX-DSX1-MIB", "lCV15MinThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "lCV24HrThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "lES15MinThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "lES24HrThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "lSES15MinThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "lSES24HrThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRC15MinThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRC24HrThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCES15MinThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCES24HrThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCSES15MinThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCSES24HrThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "sEFS15MinThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "sEFS24HrThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "aISS15MinThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "aISS24HrThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "uAS15MinThreshold"),
        ("CISCO-MGX82XX-DSX1-MIB", "uAS24HrThreshold"))
)
if mibBuilder.loadTexts:
    cmDsx1AlarmConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmDsx1AlarmConfGroup.setDescription("The collection of objects used for DS1/E1 Alarm threshold configuration.")

cmDsx1AlarmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 58, 2, 1, 5)
)
cmDsx1AlarmGroup.setObjects(
      *(("CISCO-MGX82XX-DSX1-MIB", "almLineNum"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineAlarmState"),
        ("CISCO-MGX82XX-DSX1-MIB", "lineStatisticalAlarmState"),
        ("CISCO-MGX82XX-DSX1-MIB", "lCVCurrent"),
        ("CISCO-MGX82XX-DSX1-MIB", "lCV15MinBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "lCV24HrBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "lESCurrent"),
        ("CISCO-MGX82XX-DSX1-MIB", "lES15MinBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "lES24HrBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "lSESCurrent"),
        ("CISCO-MGX82XX-DSX1-MIB", "lSES15MinBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "lSES24HrBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCCurrent"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRC15MinBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRC24HrBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCESCurrent"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCES15MinBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCES24HrBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCSESCurrent"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCSES15MinBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "cRCSES24HrBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "sEFSCurrent"),
        ("CISCO-MGX82XX-DSX1-MIB", "sEFS15MinBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "sEFS24HrBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "aISSCurrent"),
        ("CISCO-MGX82XX-DSX1-MIB", "aISS15MinBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "aISS24HrBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "uASCurrent"),
        ("CISCO-MGX82XX-DSX1-MIB", "uAS15MinBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "uAS24HrBucket"),
        ("CISCO-MGX82XX-DSX1-MIB", "percentEFS"),
        ("CISCO-MGX82XX-DSX1-MIB", "alarmClrButton"))
)
if mibBuilder.loadTexts:
    cmDsx1AlarmGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmDsx1AlarmGroup.setDescription("The collection of objects used for DS1/E1 Alarm configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmDsx1Compliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 58, 2, 2, 1)
)
cmDsx1Compliance.setObjects(
      *(("CISCO-MGX82XX-DSX1-MIB", "cmDsx1GeneralGroup"),
        ("CISCO-MGX82XX-DSX1-MIB", "cmDsx1ConfGroup"),
        ("CISCO-MGX82XX-DSX1-MIB", "cmDsx1CountGroup"),
        ("CISCO-MGX82XX-DSX1-MIB", "cmDsx1AlarmConfGroup"),
        ("CISCO-MGX82XX-DSX1-MIB", "cmDsx1AlarmGroup"))
)
if mibBuilder.loadTexts:
    cmDsx1Compliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmDsx1Compliance.setDescription("The compliance statement for objects related to DS1/E1 mib.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MGX82XX-DSX1-MIB",
    **{"dsx1CnfGrp": dsx1CnfGrp,
       "dsx1CnfGrpTable": dsx1CnfGrpTable,
       "dsx1CnfGrpEntry": dsx1CnfGrpEntry,
       "lineNum": lineNum,
       "lineConnectorType": lineConnectorType,
       "lineEnable": lineEnable,
       "lineType": lineType,
       "lineCoding": lineCoding,
       "lineLength": lineLength,
       "lineXmtClockSource": lineXmtClockSource,
       "lineLoopbackCommand": lineLoopbackCommand,
       "lineSendCode": lineSendCode,
       "lineUsedTimeslotsBitMap": lineUsedTimeslotsBitMap,
       "lineLoopbackCodeDetection": lineLoopbackCodeDetection,
       "lineBERTEnable": lineBERTEnable,
       "lineBERTPattern": lineBERTPattern,
       "lineBERTResult": lineBERTResult,
       "bERTResultClrButton": bERTResultClrButton,
       "lineNumofValidEntries": lineNumofValidEntries,
       "dsx1AlmCnfGrp": dsx1AlmCnfGrp,
       "dsx1AlmCnfGrpTable": dsx1AlmCnfGrpTable,
       "dsx1AlmCnfGrpEntry": dsx1AlmCnfGrpEntry,
       "almCnfLineNum": almCnfLineNum,
       "redSeverity": redSeverity,
       "rAISeverity": rAISeverity,
       "nEAlarmUpCount": nEAlarmUpCount,
       "nEAlarmDownCount": nEAlarmDownCount,
       "nEAlarmThreshold": nEAlarmThreshold,
       "fEAlarmUpCount": fEAlarmUpCount,
       "fEAlarmDownCount": fEAlarmDownCount,
       "fEAlarmThreshold": fEAlarmThreshold,
       "statisticalAlarmSeverity": statisticalAlarmSeverity,
       "lCV15MinThreshold": lCV15MinThreshold,
       "lCV24HrThreshold": lCV24HrThreshold,
       "lES15MinThreshold": lES15MinThreshold,
       "lES24HrThreshold": lES24HrThreshold,
       "lSES15MinThreshold": lSES15MinThreshold,
       "lSES24HrThreshold": lSES24HrThreshold,
       "cRC15MinThreshold": cRC15MinThreshold,
       "cRC24HrThreshold": cRC24HrThreshold,
       "cRCES15MinThreshold": cRCES15MinThreshold,
       "cRCES24HrThreshold": cRCES24HrThreshold,
       "cRCSES15MinThreshold": cRCSES15MinThreshold,
       "cRCSES24HrThreshold": cRCSES24HrThreshold,
       "sEFS15MinThreshold": sEFS15MinThreshold,
       "sEFS24HrThreshold": sEFS24HrThreshold,
       "aISS15MinThreshold": aISS15MinThreshold,
       "aISS24HrThreshold": aISS24HrThreshold,
       "uAS15MinThreshold": uAS15MinThreshold,
       "uAS24HrThreshold": uAS24HrThreshold,
       "dsx1AlmGrp": dsx1AlmGrp,
       "dsx1AlmGrpTable": dsx1AlmGrpTable,
       "dsx1AlmGrpEntry": dsx1AlmGrpEntry,
       "almLineNum": almLineNum,
       "lineAlarmState": lineAlarmState,
       "lineStatisticalAlarmState": lineStatisticalAlarmState,
       "lCVCurrent": lCVCurrent,
       "lCV15MinBucket": lCV15MinBucket,
       "lCV24HrBucket": lCV24HrBucket,
       "lESCurrent": lESCurrent,
       "lES15MinBucket": lES15MinBucket,
       "lES24HrBucket": lES24HrBucket,
       "lSESCurrent": lSESCurrent,
       "lSES15MinBucket": lSES15MinBucket,
       "lSES24HrBucket": lSES24HrBucket,
       "cRCCurrent": cRCCurrent,
       "cRC15MinBucket": cRC15MinBucket,
       "cRC24HrBucket": cRC24HrBucket,
       "cRCESCurrent": cRCESCurrent,
       "cRCES15MinBucket": cRCES15MinBucket,
       "cRCES24HrBucket": cRCES24HrBucket,
       "cRCSESCurrent": cRCSESCurrent,
       "cRCSES15MinBucket": cRCSES15MinBucket,
       "cRCSES24HrBucket": cRCSES24HrBucket,
       "sEFSCurrent": sEFSCurrent,
       "sEFS15MinBucket": sEFS15MinBucket,
       "sEFS24HrBucket": sEFS24HrBucket,
       "aISSCurrent": aISSCurrent,
       "aISS15MinBucket": aISS15MinBucket,
       "aISS24HrBucket": aISS24HrBucket,
       "uASCurrent": uASCurrent,
       "uAS15MinBucket": uAS15MinBucket,
       "uAS24HrBucket": uAS24HrBucket,
       "percentEFS": percentEFS,
       "alarmClrButton": alarmClrButton,
       "dsx1CntGrp": dsx1CntGrp,
       "dsx1CntGrpTable": dsx1CntGrpTable,
       "dsx1CntGrpEntry": dsx1CntGrpEntry,
       "cntLineNum": cntLineNum,
       "rcvLOSCount": rcvLOSCount,
       "rcvOOFCount": rcvOOFCount,
       "rcvRAICount": rcvRAICount,
       "rcvFECount": rcvFECount,
       "counterClearButton": counterClearButton,
       "ciscoMgx82xxDsx1MIB": ciscoMgx82xxDsx1MIB,
       "cmDsx1MIBConformance": cmDsx1MIBConformance,
       "cmDsx1MIBGroups": cmDsx1MIBGroups,
       "cmDsx1GeneralGroup": cmDsx1GeneralGroup,
       "cmDsx1ConfGroup": cmDsx1ConfGroup,
       "cmDsx1CountGroup": cmDsx1CountGroup,
       "cmDsx1AlarmConfGroup": cmDsx1AlarmConfGroup,
       "cmDsx1AlarmGroup": cmDsx1AlarmGroup,
       "cmDsx1MIBCompliances": cmDsx1MIBCompliances,
       "cmDsx1Compliance": cmDsx1Compliance}
)
