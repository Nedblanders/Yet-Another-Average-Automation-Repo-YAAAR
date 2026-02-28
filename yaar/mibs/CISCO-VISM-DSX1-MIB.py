# SNMP MIB module (CISCO-VISM-DSX1-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-DSX1-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:12:27 2026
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

(dsx1,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "dsx1")

(dsx1AlmGrp,) = mibBuilder.importSymbols(
    "CISCO-MGX82XX-DSX1-MIB",
    "dsx1AlmGrp")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoVismDsx1MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 79)
)
if mibBuilder.loadTexts:
    ciscoVismDsx1MIB.setRevisions(
        ("2005-09-30 00:00",
         "2005-01-20 00:00",
         "2004-04-16 00:00",
         "2004-03-09 00:00",
         "2004-02-17 00:00",
         "2004-02-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVismDsx1MIB.setLastUpdated("200509300000Z")
if mibBuilder.loadTexts:
    ciscoVismDsx1MIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismDsx1MIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismDsx1MIB.setDescription("The MIB module to configure DS1/E1 interface objects in a Voice Interworking Service Module (VISM) module. This MIB is an extension to CISCO-MGX82XX-DSX1-MIB for DS1/E1 configuration in VISM. Terms used: CID: Channel Identifier CAS: Channel Associated Signaling CCS: Common Channel Signaling DTMF: Dual Tone Multi Frequency NSE: Name Signal Event NTE: Name Telephony Event PVC: Permanent Virtual Circuit ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Dsx1AlmHistoryTable_Object = MibTable
dsx1AlmHistoryTable = _Dsx1AlmHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2)
)
if mibBuilder.loadTexts:
    dsx1AlmHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1AlmHistoryTable.setDescription("The TDM line interface alarm history table.")
_Dsx1AlmHistoryEntry_Object = MibTableRow
dsx1AlmHistoryEntry = _Dsx1AlmHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1)
)
dsx1AlmHistoryEntry.setIndexNames(
    (0, "CISCO-VISM-DSX1-MIB", "almlineNumber"),
    (0, "CISCO-VISM-DSX1-MIB", "almIntervalNumber"),
)
if mibBuilder.loadTexts:
    dsx1AlmHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1AlmHistoryEntry.setDescription("An entry in the DS1/E1 Alarm History table.")


class _AlmlineNumber_Type(Integer32):
    """Custom type almlineNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_AlmlineNumber_Type.__name__ = "Integer32"
_AlmlineNumber_Object = MibTableColumn
almlineNumber = _AlmlineNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 1),
    _AlmlineNumber_Type()
)
almlineNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    almlineNumber.setStatus("current")
if mibBuilder.loadTexts:
    almlineNumber.setDescription("This object is the identifier of a DS1/E1 Interface on a managed device. ")


class _AlmIntervalNumber_Type(Integer32):
    """Custom type almIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_AlmIntervalNumber_Type.__name__ = "Integer32"
_AlmIntervalNumber_Object = MibTableColumn
almIntervalNumber = _AlmIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 2),
    _AlmIntervalNumber_Type()
)
almIntervalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    almIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    almIntervalNumber.setDescription("This is the alarm interval number which associates with time interval alarms occurred. ")
_LCV_Type = Counter32
_LCV_Object = MibTableColumn
lCV = _LCV_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 3),
    _LCV_Type()
)
lCV.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lCV.setStatus("current")
if mibBuilder.loadTexts:
    lCV.setDescription("The accumulated number of Line code violations encountered on the DS1 interface. ")
_LES_Type = Counter32
_LES_Object = MibTableColumn
lES = _LES_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 4),
    _LES_Type()
)
lES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lES.setStatus("current")
if mibBuilder.loadTexts:
    lES.setDescription("The accumulated number of Line code violations Errored Seconds encountered on the DS1 interface. ")
_LSES_Type = Counter32
_LSES_Object = MibTableColumn
lSES = _LSES_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 5),
    _LSES_Type()
)
lSES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lSES.setStatus("current")
if mibBuilder.loadTexts:
    lSES.setDescription("The accumulated number of LCV (Line Code Violations) Severely Errored Seconds encountered on the DS1 interface. ")
_CRC_Type = Counter32
_CRC_Object = MibTableColumn
cRC = _CRC_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 6),
    _CRC_Type()
)
cRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRC.setStatus("current")
if mibBuilder.loadTexts:
    cRC.setDescription("The accumulated number of P Bit code violations encountered on the DS1 interface. ")
_CRCES_Type = Counter32
_CRCES_Object = MibTableColumn
cRCES = _CRCES_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 7),
    _CRCES_Type()
)
cRCES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRCES.setStatus("current")
if mibBuilder.loadTexts:
    cRCES.setDescription("The accumulated number of PVC Errored Seconds encountered on the DS1 interface. ")
_CRCSES_Type = Counter32
_CRCSES_Object = MibTableColumn
cRCSES = _CRCSES_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 8),
    _CRCSES_Type()
)
cRCSES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRCSES.setStatus("current")
if mibBuilder.loadTexts:
    cRCSES.setDescription("The accumulated number of P Bit code violations Severely Errored Seconds encountered on the DS1 interface. ")
_SEFS_Type = Counter32
_SEFS_Object = MibTableColumn
sEFS = _SEFS_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 9),
    _SEFS_Type()
)
sEFS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sEFS.setStatus("current")
if mibBuilder.loadTexts:
    sEFS.setDescription("The accumulated number of Severely Errored Framing Seconds encountered on the DS1 interface. ")
_AISS_Type = Counter32
_AISS_Object = MibTableColumn
aISS = _AISS_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 10),
    _AISS_Type()
)
aISS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    aISS.setStatus("current")
if mibBuilder.loadTexts:
    aISS.setDescription("The accumulated number of AIS Severely Errored Seconds encountered on the DS1 interface. ")
_UAS_Type = Counter32
_UAS_Object = MibTableColumn
uAS = _UAS_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 11),
    _UAS_Type()
)
uAS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    uAS.setStatus("current")
if mibBuilder.loadTexts:
    uAS.setDescription("The accumulated number of Unavailable Seconds encountered on the DS1 interface. ")


class _PercentErrorFreeSecs_Type(Integer32):
    """Custom type percentErrorFreeSecs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_PercentErrorFreeSecs_Type.__name__ = "Integer32"
_PercentErrorFreeSecs_Object = MibTableColumn
percentErrorFreeSecs = _PercentErrorFreeSecs_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 12),
    _PercentErrorFreeSecs_Type()
)
percentErrorFreeSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    percentErrorFreeSecs.setStatus("current")
if mibBuilder.loadTexts:
    percentErrorFreeSecs.setDescription("The accumulated the percentage of LCV (Line Code Violation) Error Free Seconds. ")
_RcvLOSCnt_Type = Counter32
_RcvLOSCnt_Object = MibTableColumn
rcvLOSCnt = _RcvLOSCnt_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 13),
    _RcvLOSCnt_Type()
)
rcvLOSCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvLOSCnt.setStatus("current")
if mibBuilder.loadTexts:
    rcvLOSCnt.setDescription("The accumulated number of LOS (Loss of Signal) detected with or without integrating to LOS alarm on the DS1 interface. ")
_RcvOOFCnt_Type = Counter32
_RcvOOFCnt_Object = MibTableColumn
rcvOOFCnt = _RcvOOFCnt_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 14),
    _RcvOOFCnt_Type()
)
rcvOOFCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvOOFCnt.setStatus("current")
if mibBuilder.loadTexts:
    rcvOOFCnt.setDescription("The accumulated number of OOF (Out of Frame) detected with or without integrating to OOF alarm on the DS1 interface. ")
_RcvRAICnt_Type = Counter32
_RcvRAICnt_Object = MibTableColumn
rcvRAICnt = _RcvRAICnt_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 15),
    _RcvRAICnt_Type()
)
rcvRAICnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvRAICnt.setStatus("current")
if mibBuilder.loadTexts:
    rcvRAICnt.setDescription("The accumulated number of Yellow Alarms detected with or without integrating to RAI alarm on the DS1 interface. ")
_RcvFECnt_Type = Counter32
_RcvFECnt_Object = MibTableColumn
rcvFECnt = _RcvFECnt_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 16),
    _RcvFECnt_Type()
)
rcvFECnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFECnt.setStatus("current")
if mibBuilder.loadTexts:
    rcvFECnt.setDescription("The accumulated number of Framing Pattern Errors encountered on a DS1/E1 interface. ")


class _Dsx1AlmClrButton_Type(Integer32):
    """Custom type dsx1AlmClrButton based on Integer32"""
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


_Dsx1AlmClrButton_Type.__name__ = "Integer32"
_Dsx1AlmClrButton_Object = MibTableColumn
dsx1AlmClrButton = _Dsx1AlmClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 17),
    _Dsx1AlmClrButton_Type()
)
dsx1AlmClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1AlmClrButton.setStatus("current")
if mibBuilder.loadTexts:
    dsx1AlmClrButton.setDescription("This variable is used to clear all the alarms for the line/interval. ")
_Dsx1TxUncontrolledSlips_Type = Counter32
_Dsx1TxUncontrolledSlips_Object = MibTableColumn
dsx1TxUncontrolledSlips = _Dsx1TxUncontrolledSlips_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 18),
    _Dsx1TxUncontrolledSlips_Type()
)
dsx1TxUncontrolledSlips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TxUncontrolledSlips.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TxUncontrolledSlips.setDescription("This counter counts the number of uncontrolled slips in the transmit direction during this interval. ")
_Dsx1RxUncontrolledSlips_Type = Counter32
_Dsx1RxUncontrolledSlips_Object = MibTableColumn
dsx1RxUncontrolledSlips = _Dsx1RxUncontrolledSlips_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 19),
    _Dsx1RxUncontrolledSlips_Type()
)
dsx1RxUncontrolledSlips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1RxUncontrolledSlips.setStatus("current")
if mibBuilder.loadTexts:
    dsx1RxUncontrolledSlips.setDescription("This counter counts the number of uncontrolled slips in the receive direction during this interval. ")
_Dsx1TxFrameSlips_Type = Counter32
_Dsx1TxFrameSlips_Object = MibTableColumn
dsx1TxFrameSlips = _Dsx1TxFrameSlips_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 20),
    _Dsx1TxFrameSlips_Type()
)
dsx1TxFrameSlips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TxFrameSlips.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TxFrameSlips.setDescription("This counter counts the number of frame slips in the transmit direction during this interval. ")
_Dsx1RxFrameSlips_Type = Counter32
_Dsx1RxFrameSlips_Object = MibTableColumn
dsx1RxFrameSlips = _Dsx1RxFrameSlips_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 1, 3, 2, 1, 21),
    _Dsx1RxFrameSlips_Type()
)
dsx1RxFrameSlips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1RxFrameSlips.setStatus("current")
if mibBuilder.loadTexts:
    dsx1RxFrameSlips.setDescription("This counter counts the number of frame slips in the receive direction during this interval. ")
_Dsx1Vism_ObjectIdentity = ObjectIdentity
dsx1Vism = _Dsx1Vism_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5)
)
_Dsx1VismCnfGrp_ObjectIdentity = ObjectIdentity
dsx1VismCnfGrp = _Dsx1VismCnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1)
)
_Dsx1VismCnfGrpTable_Object = MibTable
dsx1VismCnfGrpTable = _Dsx1VismCnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1)
)
if mibBuilder.loadTexts:
    dsx1VismCnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1VismCnfGrpTable.setDescription("The VISM specific DS1/E1 configuration table. This table contains the additional VISM configuration information for DS1/E1. ")
_Dsx1VismCnfGrpEntry_Object = MibTableRow
dsx1VismCnfGrpEntry = _Dsx1VismCnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1)
)
dsx1VismCnfGrpEntry.setIndexNames(
    (0, "CISCO-VISM-DSX1-MIB", "vismLineNum"),
)
if mibBuilder.loadTexts:
    dsx1VismCnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1VismCnfGrpEntry.setDescription("An entry in the VISM Dsx1 Configuration table. An entry is created when a DS1/E1 is added. An entry is deleted when a DS1/E1 is deleted. The DS1/E1 is specify by 'lineEnable' object in CISCO-MGX82XX-DSX1-MIB. ")


class _VismLineNum_Type(Integer32):
    """Custom type vismLineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_VismLineNum_Type.__name__ = "Integer32"
_VismLineNum_Object = MibTableColumn
vismLineNum = _VismLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 1),
    _VismLineNum_Type()
)
vismLineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLineNum.setStatus("current")
if mibBuilder.loadTexts:
    vismLineNum.setDescription("This object identifies the DS1/E1 interface number. ")


class _VismEcanEnabled_Type(Integer32):
    """Custom type vismEcanEnabled based on Integer32"""
    defaultValue = 2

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


_VismEcanEnabled_Type.__name__ = "Integer32"
_VismEcanEnabled_Object = MibTableColumn
vismEcanEnabled = _VismEcanEnabled_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 2),
    _VismEcanEnabled_Type()
)
vismEcanEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismEcanEnabled.setStatus("current")
if mibBuilder.loadTexts:
    vismEcanEnabled.setDescription("This object disable/enable echo cancellation. 'disable' : disable echo cancellation. 'enable' : enable echo cancellation. ")


class _VismEcanToneDisable_Type(Integer32):
    """Custom type vismEcanToneDisable based on Integer32"""
    defaultValue = 4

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
        *(("ignore", 1),
          ("g-164", 2),
          ("reserve", 3),
          ("g-165", 4))
    )


_VismEcanToneDisable_Type.__name__ = "Integer32"
_VismEcanToneDisable_Object = MibTableColumn
vismEcanToneDisable = _VismEcanToneDisable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 3),
    _VismEcanToneDisable_Type()
)
vismEcanToneDisable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismEcanToneDisable.setStatus("deprecated")
if mibBuilder.loadTexts:
    vismEcanToneDisable.setDescription("This object determines the behavior of the echo canceler in the presence of a modem. 'ignore': Ignore 2100 Hz modem answer tone. 'g-164' : G-164 mode, disable the canceler for all the tones, phase reversing or not. 'reserve': Reserved setting the value to 'reserve(3)' results in BadValue error. 'g-165': G.165 mode, disable the canceler for phase reversing tone only (V.8 modulated phase reversing tone as well as the V.fast non standard phase reversing tone). ")


class _VismEcanCnfNRN_Type(Integer32):
    """Custom type vismEcanCnfNRN based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("reenableOnModemData", 1),
          ("reenableOnCallEnd", 2))
    )


_VismEcanCnfNRN_Type.__name__ = "Integer32"
_VismEcanCnfNRN_Object = MibTableColumn
vismEcanCnfNRN = _VismEcanCnfNRN_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 4),
    _VismEcanCnfNRN_Type()
)
vismEcanCnfNRN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismEcanCnfNRN.setStatus("deprecated")
if mibBuilder.loadTexts:
    vismEcanCnfNRN.setDescription("Echo canceler re-enable (NRN). This object determines when an echo canceler re-enable and begins cancellation after it has been disabled. 'reenableOnModemData': Re-enable canceler when modem data is gone (low energy). 'reenableOnCallEnd' : Re-enable canceler at end of call, This object is not applicable when vismEcanToneDisable 'ignore'. ")


class _VismEcanTail_Type(Integer32):
    """Custom type vismEcanTail based on Integer32"""
    defaultValue = 32

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(24, 128),
    )


_VismEcanTail_Type.__name__ = "Integer32"
_VismEcanTail_Object = MibTableColumn
vismEcanTail = _VismEcanTail_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 5),
    _VismEcanTail_Type()
)
vismEcanTail.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismEcanTail.setStatus("current")
if mibBuilder.loadTexts:
    vismEcanTail.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismEcanTail.setDescription("This object identifies the maximum tail. The object should be set just higher than the worst round trip delay anticipated. Convergence times may increase for longer tails and more resource will be used. Only following discrete values are allowed: 24, 32, 48, 64, 80, 96, 112 and 128.")


class _VismEcanREC_Type(Integer32):
    """Custom type vismEcanREC based on Integer32"""
    defaultValue = 2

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
        *(("cancelOnly", 1),
          ("suppressResidual", 2),
          ("reserved", 3),
          ("comfortNoise", 4))
    )


_VismEcanREC_Type.__name__ = "Integer32"
_VismEcanREC_Object = MibTableColumn
vismEcanREC = _VismEcanREC_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 6),
    _VismEcanREC_Type()
)
vismEcanREC.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismEcanREC.setStatus("current")
if mibBuilder.loadTexts:
    vismEcanREC.setDescription("Residual Echo Control (REC) instructs the canceler how to treat echo remaining after cancellation. 'cancelOnly' : REC is disabled. 'suppressResidual': The residual echo is replaced with silence. 'comfortNoise' : Noise is injected in place of residual echo at the same level as the ambient noise at the near end. 'reserved' : Results in BadValue error. ")


class _VismCompCnfVAD_Type(Integer32):
    """Custom type vismCompCnfVAD based on Integer32"""
    defaultValue = 2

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


_VismCompCnfVAD_Type.__name__ = "Integer32"
_VismCompCnfVAD_Object = MibTableColumn
vismCompCnfVAD = _VismCompCnfVAD_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 7),
    _VismCompCnfVAD_Type()
)
vismCompCnfVAD.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCompCnfVAD.setStatus("current")
if mibBuilder.loadTexts:
    vismCompCnfVAD.setDescription("This object identifies VAD (Voice Activity Detection). 'disable': Disable VAD on the compression DSPs. 'enable' : Enable VAD on the compression DSPs. ")


class _VismSignalingType_Type(Integer32):
    """Custom type vismSignalingType based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("cas", 1),
          ("ccs", 2),
          ("none", 3))
    )


_VismSignalingType_Type.__name__ = "Integer32"
_VismSignalingType_Object = MibTableColumn
vismSignalingType = _VismSignalingType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 8),
    _VismSignalingType_Type()
)
vismSignalingType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismSignalingType.setStatus("current")
if mibBuilder.loadTexts:
    vismSignalingType.setDescription("This object specifies the type of signaling used for the line. 'cas' : Channel Associated Signaling. 'ccs' : Common Channel Signaling. 'none' : No signaling used. This cannot be modified if endpoints are present. and if CIDs/CCS channels are associated with this line in aal2Trunking mode. Setting of this object to CAS signaling type is not allowed if any of the DS0s on this line have loop back set to RemoteLoop or if any of the DS0's has ds0InsertLocalCas enabled. RemoteLoop and ds0InsertLocalCas from CISCO-VISM-DSX0-MIB. Line signaling type cannot be changed if there are endpoints present, irrespective of mode/application. ")


class _VismCcsChannels_Type(Integer32):
    """Custom type vismCcsChannels based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismCcsChannels_Type.__name__ = "Integer32"
_VismCcsChannels_Object = MibTableColumn
vismCcsChannels = _VismCcsChannels_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 9),
    _VismCcsChannels_Type()
)
vismCcsChannels.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCcsChannels.setStatus("current")
if mibBuilder.loadTexts:
    vismCcsChannels.setDescription("This object describes the CCS signaling channels or DS0s (also referred to as D-channel). It is used only for lines configured as CCS signaling type. It is a bit map of the DS0s configured as D channel. A one in the bit position represents that DS0 as the D channel. In most of the applications, only one D channel per T or E span is required. However, since some applications may require multiple D channels, this is supported by providing a bit map. This attribute is set by 'addccs' CLI command. ")


class _VismCadenceTime_Type(Integer32):
    """Custom type vismCadenceTime based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 200),
    )


_VismCadenceTime_Type.__name__ = "Integer32"
_VismCadenceTime_Object = MibTableColumn
vismCadenceTime = _VismCadenceTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 10),
    _VismCadenceTime_Type()
)
vismCadenceTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCadenceTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    vismCadenceTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismCadenceTime.setDescription("This object describes the cadence time for CAS signals. This object is applicable only for CAS backhaul applications. For trunking application it is not applicable. ")


class _VismTrunkConditionEnable_Type(TruthValue):
    """Custom type vismTrunkConditionEnable based on TruthValue"""
    defaultValue = 2


_VismTrunkConditionEnable_Type.__name__ = "TruthValue"
_VismTrunkConditionEnable_Object = MibTableColumn
vismTrunkConditionEnable = _VismTrunkConditionEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 11),
    _VismTrunkConditionEnable_Type()
)
vismTrunkConditionEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismTrunkConditionEnable.setStatus("current")
if mibBuilder.loadTexts:
    vismTrunkConditionEnable.setDescription("This object determines if trunk conditioning should be enabled or disabled on this line. If this object is set to true(1), VISM will do trunk conditioning on the affected DS0s on this line when it sees an alarm (AIS) on the ATM side, instead of sending AIS on the line side. If there are endpoints or CCS channels enabled on a line then setting of this object is not allowed. Trunk conditioning: VISM will transmit idle code pattern for the first 2.5 secs and then will transmit seized code which is configured in ds0IdleCode and ds0SeizedCode respectively, ds0IdleCode and ds0SeizedCode from CISCO-VISM-DSX0-MIB. This object is applicable only in trunking application. This object can be set in all applications but will be applicable in trunking application only. ")
_VismDsx1CircuitIdentifier_Type = DisplayString
_VismDsx1CircuitIdentifier_Object = MibTableColumn
vismDsx1CircuitIdentifier = _VismDsx1CircuitIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 12),
    _VismDsx1CircuitIdentifier_Type()
)
vismDsx1CircuitIdentifier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1CircuitIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1CircuitIdentifier.setDescription("This object is the identifier of a T1/E1 line. It contains alphanumeric description of a line for the purpose of better identification. ")


class _VismDsx1TxDigitOrder_Type(Integer32):
    """Custom type vismDsx1TxDigitOrder based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("aniThenDnis", 1),
          ("dnisThenAni", 2))
    )


_VismDsx1TxDigitOrder_Type.__name__ = "Integer32"
_VismDsx1TxDigitOrder_Object = MibTableColumn
vismDsx1TxDigitOrder = _VismDsx1TxDigitOrder_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 13),
    _VismDsx1TxDigitOrder_Type()
)
vismDsx1TxDigitOrder.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1TxDigitOrder.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1TxDigitOrder.setDescription("When the call agent hands the ANI (Automatic Number Identification, denoting the calling party number) and the DNIS (Destination Number Identification Service, indicating the called party number) to the gateway for dialing out, the gateway (by default) dials out the ANI followed by the DNIS. This object indicates the order in which ANI and DNIs will be dialed out from this (outgoing) interface. ")


class _VismDsx1TonePlanRegion_Type(DisplayString):
    """Custom type vismDsx1TonePlanRegion based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_VismDsx1TonePlanRegion_Type.__name__ = "DisplayString"
_VismDsx1TonePlanRegion_Object = MibTableColumn
vismDsx1TonePlanRegion = _VismDsx1TonePlanRegion_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 14),
    _VismDsx1TonePlanRegion_Type()
)
vismDsx1TonePlanRegion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1TonePlanRegion.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1TonePlanRegion.setDescription("This object specifies regional tone plan string. If the value of the object is 'NULL' then it will be considered non usable, and non 'NULL' is (usable or activated and related to an entry in the vismTonePlanTable table). This object must be compatible with the vismDsx1TonePlanVersion object below, where both objects must either be NULL or where both objects must be non NULL. The vismTonePlanTable table consists of 32 slots which are configurable (provisionable) followed by a release dependent number of slots for built-in entries which are not configurable, but loaded from values stored in the internal firmware of the release. As releases are continued, the number of built-in slots will typically increase. The total number of slots in this table consists of the sum of the 32 provisionable slots plus an unspecified number of built-in slots and the built-in number and this sum represents the size of this table. In the case where these two objects are non NULL, this object, along with the vismDsx1TonePlanVersion object below, must exactly match an entry in the vismTonePlanTable. In the case where these objects are considered to be a NULL object, its behavior and contents are described in paragraph five of this description block. The allowed range and contents of this object in the non NULL case is the same as the tonePlanRegionName object in the vismTonePlanTable. This object will thus consist of a 1 to 64 alphabetic, numeric, or underscore character string, with no embedded spaces. And this object plus the vismDsx1TonePlanVersion object below, must exactly match an existing valid entry in the vismTonePlanTable, vismTonePlanTable is specify in CISCO-WAN-VISM-TONE-PLAN-MIB. In the case where this object is NULL, this object will consist of a single space character of size one. A NULL value for this object will make the vismDsx1RingingTO, vismDsx1RingBackTO, vismDsx1BusyTO, vismDsx1ReorderTO, vismDsx1DialTO, vismDsx1StutterDialTO, vismDsx1OffHookAlertTO, and vismDsx1RemoteRingback. ")


class _VismDsx1TonePlanVersion_Type(Integer32):
    """Custom type vismDsx1TonePlanVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismDsx1TonePlanVersion_Type.__name__ = "Integer32"
_VismDsx1TonePlanVersion_Object = MibTableColumn
vismDsx1TonePlanVersion = _VismDsx1TonePlanVersion_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 15),
    _VismDsx1TonePlanVersion_Type()
)
vismDsx1TonePlanVersion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1TonePlanVersion.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1TonePlanVersion.setDescription("This object will either be considered NULL (i.e. non usable) or non NULL (usable or activated and related to an entry in the vismTonePlanTable table). This object must be compatible with the vismDsx1TonePlanRegion object above, where both objects must either be NULL or where both objects must be non NULL. The vismTonePlanTable table consists of 32 slots which are configurable (provisionable) followed by a release dependent number of slots for built-in entries which are not configurable, but loaded from values stored in the internal firmware of the release. As releases are continued, the number of built-in slots will typically increase. The total number of slots in this table consists of the sum of the 32 provisionable slots plus an unspecified number of built-in slots and the built-in number and this sum represents the size of this table. In the case where these two objects are non NULL, this object, along with the vismDsx1TonePlanRegion object above, must exactly match an entry in the vismTonePlanTable. In the case where these objects are considered to be a NULL object, its behavior and contents are described in paragraph five of this description block. The allowed range and contents of this object in the non NULL case is the same as the tonePlanVersionNumber object in the vismTonePlanTable. This object will thus consist of a non zero numeric value. And this object plus the vismDsx1TonePlanRegion object above, must exactly match an existing valid entry in the vismTonePlanTable. In the case where this object is NULL, this object will consist of a zero numeric value. A NULL value for this object will make the vismDsx1RingingTO, vismDsx1RingBackTO, vismDsx1BusyTO, vismDsx1ReorderTO, vismDsx1DialTO, vismDsx1StutterDialTO, vismDsx1OffHookAlertTO, and vismDsx1RemoteRingback. ")


class _VismDsx1RingingTO_Type(Integer32):
    """Custom type vismDsx1RingingTO based on Integer32"""
    defaultValue = 180

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_VismDsx1RingingTO_Type.__name__ = "Integer32"
_VismDsx1RingingTO_Object = MibTableColumn
vismDsx1RingingTO = _VismDsx1RingingTO_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 16),
    _VismDsx1RingingTO_Type()
)
vismDsx1RingingTO.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1RingingTO.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1RingingTO.setUnits("seconds")
if mibBuilder.loadTexts:
    vismDsx1RingingTO.setDescription("Time in seconds for which the ringing cadence will be generated towards the basic PBX unless interrupted (e.g. by the answer from the called party or a delete connection command from the Call Agent). This is also the time for which remote inband ring back tone will be played towards the packet network. The value Zero indicates that the cadence will be generated indefinitely unless interrupted. This MIB object is not applicable unless the value of vismDsx1TonePlanRegion and vismDsx1TonePlanVersion MIB objects are not 'NULL' string. ")


class _VismDsx1RingBackTO_Type(Integer32):
    """Custom type vismDsx1RingBackTO based on Integer32"""
    defaultValue = 180

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_VismDsx1RingBackTO_Type.__name__ = "Integer32"
_VismDsx1RingBackTO_Object = MibTableColumn
vismDsx1RingBackTO = _VismDsx1RingBackTO_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 17),
    _VismDsx1RingBackTO_Type()
)
vismDsx1RingBackTO.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1RingBackTO.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1RingBackTO.setUnits("seconds")
if mibBuilder.loadTexts:
    vismDsx1RingBackTO.setDescription("Time in seconds for which the local ring back tone (towards the TDM) will be generated unless interrupted (e.g. by the answer from the called party or a delete connection command from the Call Agent). The value Zero indicates that the tone will be generated indefinitely unless interrupted. This MIB object is not applicable unless the value of vismDsx1TonePlanRegion and vismDsx1TonePlanVersion MIB objects are not 'NULL' string. ")


class _VismDsx1BusyTO_Type(Integer32):
    """Custom type vismDsx1BusyTO based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_VismDsx1BusyTO_Type.__name__ = "Integer32"
_VismDsx1BusyTO_Object = MibTableColumn
vismDsx1BusyTO = _VismDsx1BusyTO_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 18),
    _VismDsx1BusyTO_Type()
)
vismDsx1BusyTO.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1BusyTO.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1BusyTO.setUnits("seconds")
if mibBuilder.loadTexts:
    vismDsx1BusyTO.setDescription("Time in seconds for which the busy tone will be generated unless interrupted (e.g. by the hangup from the calling party). The value Zero indicates that the tone will be generated indefinitely unless interrupted. This MIB object is not applicable unless the value of vismDsx1TonePlanRegion and vismDsx1TonePlanVersion MIB objects are not 'NULL' string. ")


class _VismDsx1ReorderTO_Type(Integer32):
    """Custom type vismDsx1ReorderTO based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_VismDsx1ReorderTO_Type.__name__ = "Integer32"
_VismDsx1ReorderTO_Object = MibTableColumn
vismDsx1ReorderTO = _VismDsx1ReorderTO_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 19),
    _VismDsx1ReorderTO_Type()
)
vismDsx1ReorderTO.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1ReorderTO.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1ReorderTO.setUnits("seconds")
if mibBuilder.loadTexts:
    vismDsx1ReorderTO.setDescription("Time in seconds for which the reorder/fast busy tone will be generated unless interrupted (e.g. by the hangup from the calling party). The value zero indicates that the tone will be generated indefinitely unless interrupted. This MIB object is not applicable unless the value of vismDsx1TonePlanRegion and vismDsx1TonePlanVersion MIB objects are not 'NULL' string. ")


class _VismDsx1DialTO_Type(Integer32):
    """Custom type vismDsx1DialTO based on Integer32"""
    defaultValue = 16

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_VismDsx1DialTO_Type.__name__ = "Integer32"
_VismDsx1DialTO_Object = MibTableColumn
vismDsx1DialTO = _VismDsx1DialTO_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 20),
    _VismDsx1DialTO_Type()
)
vismDsx1DialTO.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1DialTO.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1DialTO.setUnits("seconds")
if mibBuilder.loadTexts:
    vismDsx1DialTO.setDescription("Time in seconds for which the dial tone will be generated unless interrupted (e.g. by the first DTMF digit from the calling party). The value Zero indicates that the tone will be generated indefinitely unless interrupted. This MIB object is not applicable unless the value of vismDsx1TonePlanRegion and vismDsx1TonePlanVersion MIB objects are not 'NULL' string. ")


class _VismDsx1StutterDialTO_Type(Integer32):
    """Custom type vismDsx1StutterDialTO based on Integer32"""
    defaultValue = 16

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_VismDsx1StutterDialTO_Type.__name__ = "Integer32"
_VismDsx1StutterDialTO_Object = MibTableColumn
vismDsx1StutterDialTO = _VismDsx1StutterDialTO_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 21),
    _VismDsx1StutterDialTO_Type()
)
vismDsx1StutterDialTO.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1StutterDialTO.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1StutterDialTO.setUnits("seconds")
if mibBuilder.loadTexts:
    vismDsx1StutterDialTO.setDescription("Time in seconds for which the stutter dial tone/confirmation dial tone will be generated unless interrupted (e.g. by the first DTMF digit from the calling party). The value Zero indicates that the tone will be generated indefinitely unless interrupted. This MIB object is not applicable unless the value of vismDsx1TonePlanRegion and vismDsx1TonePlanVersion MIB objects are not 'NULL' string. ")


class _VismDsx1OffHookAlertTO_Type(Integer32):
    """Custom type vismDsx1OffHookAlertTO based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_VismDsx1OffHookAlertTO_Type.__name__ = "Integer32"
_VismDsx1OffHookAlertTO_Object = MibTableColumn
vismDsx1OffHookAlertTO = _VismDsx1OffHookAlertTO_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 22),
    _VismDsx1OffHookAlertTO_Type()
)
vismDsx1OffHookAlertTO.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1OffHookAlertTO.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1OffHookAlertTO.setUnits("seconds")
if mibBuilder.loadTexts:
    vismDsx1OffHookAlertTO.setDescription("Time in seconds for which the off-hook alert tone will be generated unless interrupted (e.g. caller hangup). The value Zero indicates that the tone will be generated indefinitely unless interrupted. This MIB object is not applicable unless the value of vismDsx1TonePlanRegion and vismDsx1TonePlanVersion MIB objects are not 'NULL' string. ")


class _VismDsx1RemoteRingback_Type(Integer32):
    """Custom type vismDsx1RemoteRingback based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("proxy", 1),
          ("inband", 2))
    )


_VismDsx1RemoteRingback_Type.__name__ = "Integer32"
_VismDsx1RemoteRingback_Object = MibTableColumn
vismDsx1RemoteRingback = _VismDsx1RemoteRingback_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 23),
    _VismDsx1RemoteRingback_Type()
)
vismDsx1RemoteRingback.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1RemoteRingback.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1RemoteRingback.setDescription("This object specifies the remote ring back method on endpoints on this DS1/E1. This object can have the following values: 'proxy(1)': This gateway sends the appropriate packet (NSE, NTE, or AAL-2 Type 3) for ring back to the originating gateway which in turn generates the ringback tone towards the TDM network. 'inband(2)': This gateway will generate the inband ringback tone towards the originating gateway over the packet network and the originating gateway plays it. This MIB object is not applicable unless the value of vismDsx1TonePlanRegion and vismDsx1TonePlanVersion MIB objects are not 'NULL' string. ")


class _VismDsx1MidcallTpart_Type(Integer32):
    """Custom type vismDsx1MidcallTpart based on Integer32"""
    defaultValue = 16

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 10000),
    )


_VismDsx1MidcallTpart_Type.__name__ = "Integer32"
_VismDsx1MidcallTpart_Object = MibTableColumn
vismDsx1MidcallTpart = _VismDsx1MidcallTpart_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 24),
    _VismDsx1MidcallTpart_Type()
)
vismDsx1MidcallTpart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1MidcallTpart.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1MidcallTpart.setUnits("seconds")
if mibBuilder.loadTexts:
    vismDsx1MidcallTpart.setDescription("This object represents the partial dial timing in seconds and is used along with a digit map as the inter-digit timer. This object is used for both CAS and non CAS endpoints when doing mid call DTMF digit reporting. The timer is not started until the first digit is entered, and the timer is restarted after each new digit is entered until either a digit map match or mismatch occurs. ")


class _VismDsx1MidcallTcrit_Type(Integer32):
    """Custom type vismDsx1MidcallTcrit based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_VismDsx1MidcallTcrit_Type.__name__ = "Integer32"
_VismDsx1MidcallTcrit_Object = MibTableColumn
vismDsx1MidcallTcrit = _VismDsx1MidcallTcrit_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 25),
    _VismDsx1MidcallTcrit_Type()
)
vismDsx1MidcallTcrit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1MidcallTcrit.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1MidcallTcrit.setUnits("seconds")
if mibBuilder.loadTexts:
    vismDsx1MidcallTcrit.setDescription("This object represents the critical timing in seconds. If used along with a digit map, the timer is started when the last digit is received i.e when no more digits are required for a digit map match. After this timer expires, the digit map match is assumed to be complete. If used without a digit map, the timer is started immediately and cancelled (but not restarted) as soon as a digit is entered. This object is used for both CAS and non CAS endpoints when doing mid call DTMF digit reporting. ")


class _VismDsx1Sa4Byte_Type(Integer32):
    """Custom type vismDsx1Sa4Byte based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismDsx1Sa4Byte_Type.__name__ = "Integer32"
_VismDsx1Sa4Byte_Object = MibTableColumn
vismDsx1Sa4Byte = _VismDsx1Sa4Byte_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 26),
    _VismDsx1Sa4Byte_Type()
)
vismDsx1Sa4Byte.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1Sa4Byte.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1Sa4Byte.setDescription("This is a spare bit on T1/E1 Framer reserved for international standardization. ")


class _VismDsx1Sa5Byte_Type(Integer32):
    """Custom type vismDsx1Sa5Byte based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismDsx1Sa5Byte_Type.__name__ = "Integer32"
_VismDsx1Sa5Byte_Object = MibTableColumn
vismDsx1Sa5Byte = _VismDsx1Sa5Byte_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 27),
    _VismDsx1Sa5Byte_Type()
)
vismDsx1Sa5Byte.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1Sa5Byte.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1Sa5Byte.setDescription("This is a spare bit on T1/E1 Framer reserved for international standardization. ")


class _VismDsx1Sa6Byte_Type(Integer32):
    """Custom type vismDsx1Sa6Byte based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismDsx1Sa6Byte_Type.__name__ = "Integer32"
_VismDsx1Sa6Byte_Object = MibTableColumn
vismDsx1Sa6Byte = _VismDsx1Sa6Byte_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 28),
    _VismDsx1Sa6Byte_Type()
)
vismDsx1Sa6Byte.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1Sa6Byte.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1Sa6Byte.setDescription("This is a spare bit on T1/E1 Framer reserved for international standardization. ")


class _VismDsx1Sa7Byte_Type(Integer32):
    """Custom type vismDsx1Sa7Byte based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismDsx1Sa7Byte_Type.__name__ = "Integer32"
_VismDsx1Sa7Byte_Object = MibTableColumn
vismDsx1Sa7Byte = _VismDsx1Sa7Byte_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 29),
    _VismDsx1Sa7Byte_Type()
)
vismDsx1Sa7Byte.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1Sa7Byte.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1Sa7Byte.setDescription("This is a spare bit on T1/E1 Framer reserved for international standardization. ")


class _VismDsx1Sa8Byte_Type(Integer32):
    """Custom type vismDsx1Sa8Byte based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismDsx1Sa8Byte_Type.__name__ = "Integer32"
_VismDsx1Sa8Byte_Object = MibTableColumn
vismDsx1Sa8Byte = _VismDsx1Sa8Byte_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 30),
    _VismDsx1Sa8Byte_Type()
)
vismDsx1Sa8Byte.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1Sa8Byte.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1Sa8Byte.setDescription("This is a spare bit on T1/E1 Framer reserved for international standardization. ")


class _VismDsx1State_Type(Integer32):
    """Custom type vismDsx1State based on Integer32"""
    defaultValue = 6

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("invalid", 1),
          ("is", 2),
          ("oos", 3),
          ("poos", 4),
          ("coos", 5),
          ("inactive", 6))
    )


_VismDsx1State_Type.__name__ = "Integer32"
_VismDsx1State_Object = MibTableColumn
vismDsx1State = _VismDsx1State_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 31),
    _VismDsx1State_Type()
)
vismDsx1State.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismDsx1State.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1State.setDescription("This object will allow the line administrative state (in service and out of service) to be persistent. invalid (1) : invalid state. is (2) : in service oos (3) : out of service poos (4) : pending out of service coos (5) : command out of service inactive(6) : inactive ")


class _VismDsx1AdminStateControl_Type(Integer32):
    """Custom type vismDsx1AdminStateControl based on Integer32"""
    defaultValue = 4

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
        *(("inService", 1),
          ("forcefulOutOfService", 2),
          ("gracefulOutOfService", 3),
          ("inactive", 4))
    )


_VismDsx1AdminStateControl_Type.__name__ = "Integer32"
_VismDsx1AdminStateControl_Object = MibTableColumn
vismDsx1AdminStateControl = _VismDsx1AdminStateControl_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 32),
    _VismDsx1AdminStateControl_Type()
)
vismDsx1AdminStateControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1AdminStateControl.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1AdminStateControl.setDescription("This control object is used to change the service state of the line from 'is' to 'coos' or from 'coos' to 'is'. The resulting service state of the line is represented by vismDsx1State. 'inService': Transition vismDsx1State to 'is'(in service). In the course, the MG's MGCs may get notified of this transition, e.g. in the case of MGCP through emission of RSIPs to registered call agents according to policy. 'forcefulOutOfService': Take the line out-of-service forcefully. This releases any resources at the line. In the course, the MGCs may get notified of this transition, e.g. in the case of MGCP through emission of RSIPs to registered call agents according to policy. 'gracefulOutOfService': Take the line out-of-service gracefully. If there are no resources existing, vismDsx1State transitions to coos immediately. If resources exist, vismDsx1State transitions to poos thus initiating a graceful shutdown. In the course, the MG's MGCs may get notified of this transition, e.g. in the case of MGCP through emission of RSIPs to registered call agents according to policy. 'inactive': Indicates the vismDsx1State is in inactive state. ")


class _VismBearerBusyCode_Type(Integer32):
    """Custom type vismBearerBusyCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismBearerBusyCode_Type.__name__ = "Integer32"
_VismBearerBusyCode_Object = MibTableColumn
vismBearerBusyCode = _VismBearerBusyCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 33),
    _VismBearerBusyCode_Type()
)
vismBearerBusyCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismBearerBusyCode.setStatus("current")
if mibBuilder.loadTexts:
    vismBearerBusyCode.setDescription("This object is used when vismTrunkConditionEnable is enabled on a line. It is a configurable busy pattern sent out on the 'Bearer' on the channels, which are receiving remote ATM channel ID (CID) alarms. If this object is not set, it assumes a default value of 255 for E1 and 127 for T1.")


class _VismDsx1V110Enable_Type(TruthValue):
    """Custom type vismDsx1V110Enable based on TruthValue"""
    defaultValue = 2


_VismDsx1V110Enable_Type.__name__ = "TruthValue"
_VismDsx1V110Enable_Object = MibTableColumn
vismDsx1V110Enable = _VismDsx1V110Enable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 34),
    _VismDsx1V110Enable_Type()
)
vismDsx1V110Enable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1V110Enable.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1V110Enable.setDescription("This object specifies whether V.110 detection on the line is enabled or disabled. If the value of this object is 'true', V.110 detection on the line is enabled. If the value of this object is 'false', V.110 detection on the line is disabled. The vismSignalingType object must be set to ccs when enabling V.110 detection.")


class _VismDsx1AlarmLogEnable_Type(TruthValue):
    """Custom type vismDsx1AlarmLogEnable based on TruthValue"""
    defaultValue = 2


_VismDsx1AlarmLogEnable_Type.__name__ = "TruthValue"
_VismDsx1AlarmLogEnable_Object = MibTableColumn
vismDsx1AlarmLogEnable = _VismDsx1AlarmLogEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 35),
    _VismDsx1AlarmLogEnable_Type()
)
vismDsx1AlarmLogEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1AlarmLogEnable.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1AlarmLogEnable.setDescription("This object specifies whether detailed alarm logging on the DS1 is enabled or disabled. If this object is true, detailed alarm logging for the DS1 will be enabled. If this object is false, detailed alarm logging for the DS1 will be disabled. When this object is enabled, vismDsx1AlarmLogAdminTimer will indicate the time configured in minutes for which this object will continue to remain enabled. While, vismDsx1AlarmLogOperTimer will indicate the time in minutes remaining for the alarm logging to continue to remain enabled. Alarm logging can be disabled before the time specified in vismDsx1AlarmLogAdminTimer runs out. If alarm logging is disabled before the timer runs out, then on re-enabling the logging, the vismDsx1AlarmLogAdminTimer will need to be reconfigured as well.")


class _VismDsx1AlarmLogAdminTimer_Type(Unsigned32):
    """Custom type vismDsx1AlarmLogAdminTimer based on Unsigned32"""
    defaultValue = 7200

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismDsx1AlarmLogAdminTimer_Type.__name__ = "Unsigned32"
_VismDsx1AlarmLogAdminTimer_Object = MibTableColumn
vismDsx1AlarmLogAdminTimer = _VismDsx1AlarmLogAdminTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 36),
    _VismDsx1AlarmLogAdminTimer_Type()
)
vismDsx1AlarmLogAdminTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1AlarmLogAdminTimer.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1AlarmLogAdminTimer.setUnits("minutes")
if mibBuilder.loadTexts:
    vismDsx1AlarmLogAdminTimer.setDescription("This object specifies the time for which the detailed alarm logging for the DS1 will remain active. The value in this object can be set and is valid only if vismDsx1AlarmLogEnable for this DS1 is set to true. If this object is set to 0, it indicates that the alarm logging will remain active forever. Once set, this object can be overwritten as long as vismDsx1AlarmLogEnable is true. If this is done, the vismDsx1AlarmLogAdminTimer will be refreshed to take the new value set in this object.")


class _VismDsx1AlarmLogOperTimer_Type(Unsigned32):
    """Custom type vismDsx1AlarmLogOperTimer based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismDsx1AlarmLogOperTimer_Type.__name__ = "Unsigned32"
_VismDsx1AlarmLogOperTimer_Object = MibTableColumn
vismDsx1AlarmLogOperTimer = _VismDsx1AlarmLogOperTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 37),
    _VismDsx1AlarmLogOperTimer_Type()
)
vismDsx1AlarmLogOperTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismDsx1AlarmLogOperTimer.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1AlarmLogOperTimer.setUnits("minutes")
if mibBuilder.loadTexts:
    vismDsx1AlarmLogOperTimer.setDescription("This object specifies the time remaining in minutes for which the detailed alarm logging will remain active on the DS1. When this value becomes 0, it indicates that the DS1 has run through the time specified in vismDsx1AlarmLogOperTimer. This will cause the vismDsx1AlarmLogEnable to be set to false. If vismDsx1AlarmLogAdminTimer is overwritten with a new value, this object will also be set to reflect the new value.")


class _VismDsx1ElectricalSignalEnable_Type(TruthValue):
    """Custom type vismDsx1ElectricalSignalEnable based on TruthValue"""
    defaultValue = 1


_VismDsx1ElectricalSignalEnable_Type.__name__ = "TruthValue"
_VismDsx1ElectricalSignalEnable_Object = MibTableColumn
vismDsx1ElectricalSignalEnable = _VismDsx1ElectricalSignalEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 1, 1, 1, 38),
    _VismDsx1ElectricalSignalEnable_Type()
)
vismDsx1ElectricalSignalEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDsx1ElectricalSignalEnable.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1ElectricalSignalEnable.setDescription("This object specifies whether electrical signal on the line is enabled or disabled. If the value of this object is 'true', electrical signal on the line is enabled. If the value of this object is 'false', electrical signal on the line is disabled.")
_Dsx1VismStatsGrp_ObjectIdentity = ObjectIdentity
dsx1VismStatsGrp = _Dsx1VismStatsGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 2)
)
_Dsx1VismStatsGrpTable_Object = MibTable
dsx1VismStatsGrpTable = _Dsx1VismStatsGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 2, 1)
)
if mibBuilder.loadTexts:
    dsx1VismStatsGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1VismStatsGrpTable.setDescription("The VISM specific DS1/E1 statistics table. This table contains the additional VISM statistics information for DS1/E1. ")
_Dsx1VismStatsGrpEntry_Object = MibTableRow
dsx1VismStatsGrpEntry = _Dsx1VismStatsGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 2, 1, 1)
)
if mibBuilder.loadTexts:
    dsx1VismStatsGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1VismStatsGrpEntry.setDescription("An entry in the VISM Dsx1 Statistics table. This entry augments the corresponding entry in the dsx1VismCnfGrpTable. ")
_VismDsx1TotalTxUncontrolledSlips_Type = Counter32
_VismDsx1TotalTxUncontrolledSlips_Object = MibTableColumn
vismDsx1TotalTxUncontrolledSlips = _VismDsx1TotalTxUncontrolledSlips_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 2, 1, 1, 1),
    _VismDsx1TotalTxUncontrolledSlips_Type()
)
vismDsx1TotalTxUncontrolledSlips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismDsx1TotalTxUncontrolledSlips.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1TotalTxUncontrolledSlips.setDescription("The number of accumulative uncontrolled slips in the transmit direction.")
_VismDsx1TotalTxFrameSlips_Type = Counter32
_VismDsx1TotalTxFrameSlips_Object = MibTableColumn
vismDsx1TotalTxFrameSlips = _VismDsx1TotalTxFrameSlips_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 2, 1, 1, 2),
    _VismDsx1TotalTxFrameSlips_Type()
)
vismDsx1TotalTxFrameSlips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismDsx1TotalTxFrameSlips.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1TotalTxFrameSlips.setDescription("The number of accumulative frame slips in the transmit direction.")
_VismDsx1TotalRxUncontrolledSlips_Type = Counter32
_VismDsx1TotalRxUncontrolledSlips_Object = MibTableColumn
vismDsx1TotalRxUncontrolledSlips = _VismDsx1TotalRxUncontrolledSlips_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 2, 1, 1, 3),
    _VismDsx1TotalRxUncontrolledSlips_Type()
)
vismDsx1TotalRxUncontrolledSlips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismDsx1TotalRxUncontrolledSlips.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1TotalRxUncontrolledSlips.setDescription("The number of accumulative uncontrolled slips in the receive direction.")
_VismDsx1TotalRxFrameSlips_Type = Counter32
_VismDsx1TotalRxFrameSlips_Object = MibTableColumn
vismDsx1TotalRxFrameSlips = _VismDsx1TotalRxFrameSlips_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 2, 1, 1, 4),
    _VismDsx1TotalRxFrameSlips_Type()
)
vismDsx1TotalRxFrameSlips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismDsx1TotalRxFrameSlips.setStatus("current")
if mibBuilder.loadTexts:
    vismDsx1TotalRxFrameSlips.setDescription("The number of accumulative frame slips in the receive direction.")


class _VismSlipCntDiscontinuityTime_Type(TimeStamp):
    """Custom type vismSlipCntDiscontinuityTime based on TimeStamp"""
    defaultValue = 0


_VismSlipCntDiscontinuityTime_Type.__name__ = "TimeStamp"
_VismSlipCntDiscontinuityTime_Object = MibTableColumn
vismSlipCntDiscontinuityTime = _VismSlipCntDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 3, 5, 2, 1, 1, 5),
    _VismSlipCntDiscontinuityTime_Type()
)
vismSlipCntDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSlipCntDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    vismSlipCntDiscontinuityTime.setDescription("This object will represent the timestamp since sysUpTime when the statistics in this interval were discontinued. If this has the default value then it indicates that the statistics in this interval have not been discontinued.")
_CvDsx1MIBConformance_ObjectIdentity = ObjectIdentity
cvDsx1MIBConformance = _CvDsx1MIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2)
)
_CvDsx1MIBGroups_ObjectIdentity = ObjectIdentity
cvDsx1MIBGroups = _CvDsx1MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 1)
)
_CvDsx1MIBCompliances_ObjectIdentity = ObjectIdentity
cvDsx1MIBCompliances = _CvDsx1MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 2)
)
dsx1VismCnfGrpEntry.registerAugmentions(
    ("CISCO-VISM-DSX1-MIB",
     "dsx1VismStatsGrpEntry")
)
dsx1VismStatsGrpEntry.setIndexNames(*dsx1VismCnfGrpEntry.getIndexNames())

# Managed Objects groups

cvDsx1ConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 1, 1)
)
cvDsx1ConfGroup.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "vismLineNum"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanEnabled"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanToneDisable"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanCnfNRN"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanTail"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanREC"),
        ("CISCO-VISM-DSX1-MIB", "vismCompCnfVAD"),
        ("CISCO-VISM-DSX1-MIB", "vismSignalingType"),
        ("CISCO-VISM-DSX1-MIB", "vismCcsChannels"),
        ("CISCO-VISM-DSX1-MIB", "vismCadenceTime"),
        ("CISCO-VISM-DSX1-MIB", "vismTrunkConditionEnable"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1CircuitIdentifier"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TxDigitOrder"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TonePlanRegion"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TonePlanVersion"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1RingingTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1RingBackTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1BusyTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1ReorderTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1DialTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1StutterDialTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1OffHookAlertTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1RemoteRingback"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1MidcallTpart"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1MidcallTcrit"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa4Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa5Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa6Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa7Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa8Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1State"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1AdminStateControl"))
)
if mibBuilder.loadTexts:
    cvDsx1ConfGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvDsx1ConfGroup.setDescription("The collection of objects used for DS1/E1 interfaces. ")

cvDsx1AlmHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 1, 2)
)
cvDsx1AlmHistoryGroup.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "almlineNumber"),
        ("CISCO-VISM-DSX1-MIB", "almIntervalNumber"),
        ("CISCO-VISM-DSX1-MIB", "lCV"),
        ("CISCO-VISM-DSX1-MIB", "lES"),
        ("CISCO-VISM-DSX1-MIB", "lSES"),
        ("CISCO-VISM-DSX1-MIB", "cRC"),
        ("CISCO-VISM-DSX1-MIB", "cRCES"),
        ("CISCO-VISM-DSX1-MIB", "cRCSES"),
        ("CISCO-VISM-DSX1-MIB", "sEFS"),
        ("CISCO-VISM-DSX1-MIB", "aISS"),
        ("CISCO-VISM-DSX1-MIB", "uAS"),
        ("CISCO-VISM-DSX1-MIB", "percentErrorFreeSecs"),
        ("CISCO-VISM-DSX1-MIB", "rcvLOSCnt"),
        ("CISCO-VISM-DSX1-MIB", "rcvOOFCnt"),
        ("CISCO-VISM-DSX1-MIB", "rcvRAICnt"),
        ("CISCO-VISM-DSX1-MIB", "rcvFECnt"),
        ("CISCO-VISM-DSX1-MIB", "dsx1AlmClrButton"))
)
if mibBuilder.loadTexts:
    cvDsx1AlmHistoryGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvDsx1AlmHistoryGroup.setDescription("The collection of objects related to DS1/E1 alarm history. ")

cvDsx1ConfGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 1, 3)
)
cvDsx1ConfGroupRev1.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "vismLineNum"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanEnabled"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanTail"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanREC"),
        ("CISCO-VISM-DSX1-MIB", "vismCompCnfVAD"),
        ("CISCO-VISM-DSX1-MIB", "vismSignalingType"),
        ("CISCO-VISM-DSX1-MIB", "vismCcsChannels"),
        ("CISCO-VISM-DSX1-MIB", "vismTrunkConditionEnable"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1CircuitIdentifier"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TxDigitOrder"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TonePlanRegion"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TonePlanVersion"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1RingingTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1RingBackTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1BusyTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1ReorderTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1DialTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1StutterDialTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1OffHookAlertTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1RemoteRingback"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1MidcallTpart"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1MidcallTcrit"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa4Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa5Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa6Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa7Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa8Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1State"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1AdminStateControl"))
)
if mibBuilder.loadTexts:
    cvDsx1ConfGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvDsx1ConfGroupRev1.setDescription("The collection of objects related to DS1/E1 in VISM ")

cvDsx1ConfGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 1, 4)
)
cvDsx1ConfGroupRev2.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "vismLineNum"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanEnabled"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanTail"),
        ("CISCO-VISM-DSX1-MIB", "vismEcanREC"),
        ("CISCO-VISM-DSX1-MIB", "vismCompCnfVAD"),
        ("CISCO-VISM-DSX1-MIB", "vismSignalingType"),
        ("CISCO-VISM-DSX1-MIB", "vismCcsChannels"),
        ("CISCO-VISM-DSX1-MIB", "vismTrunkConditionEnable"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1CircuitIdentifier"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TxDigitOrder"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TonePlanRegion"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TonePlanVersion"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1RingingTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1RingBackTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1BusyTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1ReorderTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1DialTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1StutterDialTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1OffHookAlertTO"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1RemoteRingback"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1MidcallTpart"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1MidcallTcrit"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa4Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa5Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa6Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa7Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1Sa8Byte"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1State"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1AdminStateControl"),
        ("CISCO-VISM-DSX1-MIB", "vismBearerBusyCode"))
)
if mibBuilder.loadTexts:
    cvDsx1ConfGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cvDsx1ConfGroupRev2.setDescription("The collection of objects related to DS1/E1 in VISM ")

cvDsx1AlmHistoryGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 1, 5)
)
cvDsx1AlmHistoryGroupRev1.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "almlineNumber"),
        ("CISCO-VISM-DSX1-MIB", "almIntervalNumber"),
        ("CISCO-VISM-DSX1-MIB", "lCV"),
        ("CISCO-VISM-DSX1-MIB", "lES"),
        ("CISCO-VISM-DSX1-MIB", "lSES"),
        ("CISCO-VISM-DSX1-MIB", "cRC"),
        ("CISCO-VISM-DSX1-MIB", "cRCES"),
        ("CISCO-VISM-DSX1-MIB", "cRCSES"),
        ("CISCO-VISM-DSX1-MIB", "sEFS"),
        ("CISCO-VISM-DSX1-MIB", "aISS"),
        ("CISCO-VISM-DSX1-MIB", "uAS"),
        ("CISCO-VISM-DSX1-MIB", "percentErrorFreeSecs"),
        ("CISCO-VISM-DSX1-MIB", "rcvLOSCnt"),
        ("CISCO-VISM-DSX1-MIB", "rcvOOFCnt"),
        ("CISCO-VISM-DSX1-MIB", "rcvRAICnt"),
        ("CISCO-VISM-DSX1-MIB", "rcvFECnt"),
        ("CISCO-VISM-DSX1-MIB", "dsx1AlmClrButton"),
        ("CISCO-VISM-DSX1-MIB", "dsx1TxUncontrolledSlips"),
        ("CISCO-VISM-DSX1-MIB", "dsx1TxFrameSlips"),
        ("CISCO-VISM-DSX1-MIB", "dsx1RxUncontrolledSlips"),
        ("CISCO-VISM-DSX1-MIB", "dsx1RxFrameSlips"))
)
if mibBuilder.loadTexts:
    cvDsx1AlmHistoryGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cvDsx1AlmHistoryGroupRev1.setDescription("The collection of objects related to DS1/E1 alarm history. ")

cvDsx1StatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 1, 6)
)
cvDsx1StatsGroup.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "vismDsx1TotalTxUncontrolledSlips"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TotalTxFrameSlips"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TotalRxUncontrolledSlips"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1TotalRxFrameSlips"),
        ("CISCO-VISM-DSX1-MIB", "vismSlipCntDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    cvDsx1StatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvDsx1StatsGroup.setDescription("The collection of objects related to DS1/E1 in VISM ")

cvDsx1ConfGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 1, 7)
)
cvDsx1ConfGroupSup1.setObjects(
    ("CISCO-VISM-DSX1-MIB", "vismDsx1V110Enable")
)
if mibBuilder.loadTexts:
    cvDsx1ConfGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cvDsx1ConfGroupSup1.setDescription("The collection of objects related to DS1/E1 in VISM ")

cvDsx1AlarmLogGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 1, 8)
)
cvDsx1AlarmLogGroup.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "vismDsx1AlarmLogEnable"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1AlarmLogAdminTimer"),
        ("CISCO-VISM-DSX1-MIB", "vismDsx1AlarmLogOperTimer"))
)
if mibBuilder.loadTexts:
    cvDsx1AlarmLogGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvDsx1AlarmLogGroup.setDescription("The collection of objects related to DS1/E1 in VISM. ")

cvDsx1ElecSigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 1, 9)
)
cvDsx1ElecSigGroup.setObjects(
    ("CISCO-VISM-DSX1-MIB", "vismDsx1ElectricalSignalEnable")
)
if mibBuilder.loadTexts:
    cvDsx1ElecSigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvDsx1ElecSigGroup.setDescription("The collection of objects related to DS1/E1 electrical signals in VISM. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cvDsx1Compliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 2, 1)
)
cvDsx1Compliance.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "cvDsx1ConfGroup"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1AlmHistoryGroup"))
)
if mibBuilder.loadTexts:
    cvDsx1Compliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvDsx1Compliance.setDescription("The compliance statement for objects related to VISM DS1/E1 MIB. ")

cvDsx1ComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 2, 2)
)
cvDsx1ComplianceRev1.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "cvDsx1ConfGroupRev1"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1AlmHistoryGroup"))
)
if mibBuilder.loadTexts:
    cvDsx1ComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvDsx1ComplianceRev1.setDescription("The compliance statement for objects related to VISM DS1/E1 MIB. ")

cvDsx1ComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 2, 3)
)
cvDsx1ComplianceRev2.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "cvDsx1ConfGroupRev2"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1AlmHistoryGroup"))
)
if mibBuilder.loadTexts:
    cvDsx1ComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvDsx1ComplianceRev2.setDescription("The compliance statement for objects related to VISM DS1/E1 MIB. ")

cvDsx1ComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 2, 4)
)
cvDsx1ComplianceRev3.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "cvDsx1ConfGroupRev2"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1AlmHistoryGroupRev1"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1StatsGroup"))
)
if mibBuilder.loadTexts:
    cvDsx1ComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvDsx1ComplianceRev3.setDescription("The compliance statement for objects related to VISM DS1/E1 MIB. ")

cvDsx1ComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 2, 5)
)
cvDsx1ComplianceRev4.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "cvDsx1ConfGroupRev2"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1AlmHistoryGroupRev1"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1StatsGroup"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1ConfGroupSup1"))
)
if mibBuilder.loadTexts:
    cvDsx1ComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvDsx1ComplianceRev4.setDescription("The compliance statement for objects related to VISM DS1/E1 MIB. ")

cvDsx1ComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 79, 2, 2, 6)
)
cvDsx1ComplianceRev5.setObjects(
      *(("CISCO-VISM-DSX1-MIB", "cvDsx1ConfGroupRev2"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1AlmHistoryGroupRev1"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1StatsGroup"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1ConfGroupSup1"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1AlarmLogGroup"),
        ("CISCO-VISM-DSX1-MIB", "cvDsx1ElecSigGroup"))
)
if mibBuilder.loadTexts:
    cvDsx1ComplianceRev5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvDsx1ComplianceRev5.setDescription("The compliance statement for objects related to VISM DS1/E1 MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-DSX1-MIB",
    **{"dsx1AlmHistoryTable": dsx1AlmHistoryTable,
       "dsx1AlmHistoryEntry": dsx1AlmHistoryEntry,
       "almlineNumber": almlineNumber,
       "almIntervalNumber": almIntervalNumber,
       "lCV": lCV,
       "lES": lES,
       "lSES": lSES,
       "cRC": cRC,
       "cRCES": cRCES,
       "cRCSES": cRCSES,
       "sEFS": sEFS,
       "aISS": aISS,
       "uAS": uAS,
       "percentErrorFreeSecs": percentErrorFreeSecs,
       "rcvLOSCnt": rcvLOSCnt,
       "rcvOOFCnt": rcvOOFCnt,
       "rcvRAICnt": rcvRAICnt,
       "rcvFECnt": rcvFECnt,
       "dsx1AlmClrButton": dsx1AlmClrButton,
       "dsx1TxUncontrolledSlips": dsx1TxUncontrolledSlips,
       "dsx1RxUncontrolledSlips": dsx1RxUncontrolledSlips,
       "dsx1TxFrameSlips": dsx1TxFrameSlips,
       "dsx1RxFrameSlips": dsx1RxFrameSlips,
       "dsx1Vism": dsx1Vism,
       "dsx1VismCnfGrp": dsx1VismCnfGrp,
       "dsx1VismCnfGrpTable": dsx1VismCnfGrpTable,
       "dsx1VismCnfGrpEntry": dsx1VismCnfGrpEntry,
       "vismLineNum": vismLineNum,
       "vismEcanEnabled": vismEcanEnabled,
       "vismEcanToneDisable": vismEcanToneDisable,
       "vismEcanCnfNRN": vismEcanCnfNRN,
       "vismEcanTail": vismEcanTail,
       "vismEcanREC": vismEcanREC,
       "vismCompCnfVAD": vismCompCnfVAD,
       "vismSignalingType": vismSignalingType,
       "vismCcsChannels": vismCcsChannels,
       "vismCadenceTime": vismCadenceTime,
       "vismTrunkConditionEnable": vismTrunkConditionEnable,
       "vismDsx1CircuitIdentifier": vismDsx1CircuitIdentifier,
       "vismDsx1TxDigitOrder": vismDsx1TxDigitOrder,
       "vismDsx1TonePlanRegion": vismDsx1TonePlanRegion,
       "vismDsx1TonePlanVersion": vismDsx1TonePlanVersion,
       "vismDsx1RingingTO": vismDsx1RingingTO,
       "vismDsx1RingBackTO": vismDsx1RingBackTO,
       "vismDsx1BusyTO": vismDsx1BusyTO,
       "vismDsx1ReorderTO": vismDsx1ReorderTO,
       "vismDsx1DialTO": vismDsx1DialTO,
       "vismDsx1StutterDialTO": vismDsx1StutterDialTO,
       "vismDsx1OffHookAlertTO": vismDsx1OffHookAlertTO,
       "vismDsx1RemoteRingback": vismDsx1RemoteRingback,
       "vismDsx1MidcallTpart": vismDsx1MidcallTpart,
       "vismDsx1MidcallTcrit": vismDsx1MidcallTcrit,
       "vismDsx1Sa4Byte": vismDsx1Sa4Byte,
       "vismDsx1Sa5Byte": vismDsx1Sa5Byte,
       "vismDsx1Sa6Byte": vismDsx1Sa6Byte,
       "vismDsx1Sa7Byte": vismDsx1Sa7Byte,
       "vismDsx1Sa8Byte": vismDsx1Sa8Byte,
       "vismDsx1State": vismDsx1State,
       "vismDsx1AdminStateControl": vismDsx1AdminStateControl,
       "vismBearerBusyCode": vismBearerBusyCode,
       "vismDsx1V110Enable": vismDsx1V110Enable,
       "vismDsx1AlarmLogEnable": vismDsx1AlarmLogEnable,
       "vismDsx1AlarmLogAdminTimer": vismDsx1AlarmLogAdminTimer,
       "vismDsx1AlarmLogOperTimer": vismDsx1AlarmLogOperTimer,
       "vismDsx1ElectricalSignalEnable": vismDsx1ElectricalSignalEnable,
       "dsx1VismStatsGrp": dsx1VismStatsGrp,
       "dsx1VismStatsGrpTable": dsx1VismStatsGrpTable,
       "dsx1VismStatsGrpEntry": dsx1VismStatsGrpEntry,
       "vismDsx1TotalTxUncontrolledSlips": vismDsx1TotalTxUncontrolledSlips,
       "vismDsx1TotalTxFrameSlips": vismDsx1TotalTxFrameSlips,
       "vismDsx1TotalRxUncontrolledSlips": vismDsx1TotalRxUncontrolledSlips,
       "vismDsx1TotalRxFrameSlips": vismDsx1TotalRxFrameSlips,
       "vismSlipCntDiscontinuityTime": vismSlipCntDiscontinuityTime,
       "ciscoVismDsx1MIB": ciscoVismDsx1MIB,
       "cvDsx1MIBConformance": cvDsx1MIBConformance,
       "cvDsx1MIBGroups": cvDsx1MIBGroups,
       "cvDsx1ConfGroup": cvDsx1ConfGroup,
       "cvDsx1AlmHistoryGroup": cvDsx1AlmHistoryGroup,
       "cvDsx1ConfGroupRev1": cvDsx1ConfGroupRev1,
       "cvDsx1ConfGroupRev2": cvDsx1ConfGroupRev2,
       "cvDsx1AlmHistoryGroupRev1": cvDsx1AlmHistoryGroupRev1,
       "cvDsx1StatsGroup": cvDsx1StatsGroup,
       "cvDsx1ConfGroupSup1": cvDsx1ConfGroupSup1,
       "cvDsx1AlarmLogGroup": cvDsx1AlarmLogGroup,
       "cvDsx1ElecSigGroup": cvDsx1ElecSigGroup,
       "cvDsx1MIBCompliances": cvDsx1MIBCompliances,
       "cvDsx1Compliance": cvDsx1Compliance,
       "cvDsx1ComplianceRev1": cvDsx1ComplianceRev1,
       "cvDsx1ComplianceRev2": cvDsx1ComplianceRev2,
       "cvDsx1ComplianceRev3": cvDsx1ComplianceRev3,
       "cvDsx1ComplianceRev4": cvDsx1ComplianceRev4,
       "cvDsx1ComplianceRev5": cvDsx1ComplianceRev5}
)
