# SNMP MIB module (CISCO-VISM-HDLC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-HDLC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:12:35 2026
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

(voice,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "voice")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoVismHdlcMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 91)
)
if mibBuilder.loadTexts:
    ciscoVismHdlcMIB.setRevisions(
        ("2003-10-09 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVismHdlcMIB.setLastUpdated("200310090000Z")
if mibBuilder.loadTexts:
    ciscoVismHdlcMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismHdlcMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismHdlcMIB.setDescription("The MIB module containing table for configurating and maintaining counters for the HDLC channel on VISM service module.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismSigGrp_ObjectIdentity = ObjectIdentity
vismSigGrp = _VismSigGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6)
)
_VismHdlcChanTable_Object = MibTable
vismHdlcChanTable = _VismHdlcChanTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1)
)
if mibBuilder.loadTexts:
    vismHdlcChanTable.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcChanTable.setDescription("This table is used for maintaining the statistics info for the HDLC channels on VISM. It also keeps track of some configurable parameters required for proper operation of HDLC driver in VISM. ")
_VismHdlcChanEntry_Object = MibTableRow
vismHdlcChanEntry = _VismHdlcChanEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1)
)
vismHdlcChanEntry.setIndexNames(
    (0, "CISCO-VISM-HDLC-MIB", "vismHdlcChanNum"),
)
if mibBuilder.loadTexts:
    vismHdlcChanEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcChanEntry.setDescription("An entry for each HDLC channel.")


class _VismHdlcChanNum_Type(Integer32):
    """Custom type vismHdlcChanNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 248),
    )


_VismHdlcChanNum_Type.__name__ = "Integer32"
_VismHdlcChanNum_Object = MibTableColumn
vismHdlcChanNum = _VismHdlcChanNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 1),
    _VismHdlcChanNum_Type()
)
vismHdlcChanNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismHdlcChanNum.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcChanNum.setDescription("This object is the index of this table. It refers to the ds0IfIndex in the dsx0VismCnfTable (defined in CISCO-VISM-DSX0-MIB MIB). ")
_VismHdlcRowStatus_Type = RowStatus
_VismHdlcRowStatus_Object = MibTableColumn
vismHdlcRowStatus = _VismHdlcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 2),
    _VismHdlcRowStatus_Type()
)
vismHdlcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismHdlcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcRowStatus.setDescription("This variable allows to add, delete or modify the entry. 'createAndGo': Use this to add an entry in this table. There are two case of creating a entry: 1) a CCS (Common Channel Signaling) channel is explicitly created for AAL2 Trunking. In this case, if the DS0 already created for PRI(Primary Rate Interface) or GR-303 the request of creation should be rejected. 2) A HDLC entry will be implicitly created before creating a LAPD(D channel Data Link) entry. In this case if the DS0 is already used for AAL2 trunking the request should be rejected. No entry in LAPD shall be created. 'active': This values is returned, once the row is created 'destroy': Use this to delete an entry from this table. According to the creation, an entry can be explicitly destroyed or implicitly removed. ")


class _VismHdlcMaxFrameSize_Type(Integer32):
    """Custom type vismHdlcMaxFrameSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismHdlcMaxFrameSize_Type.__name__ = "Integer32"
_VismHdlcMaxFrameSize_Object = MibTableColumn
vismHdlcMaxFrameSize = _VismHdlcMaxFrameSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 3),
    _VismHdlcMaxFrameSize_Type()
)
vismHdlcMaxFrameSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismHdlcMaxFrameSize.setStatus("deprecated")
if mibBuilder.loadTexts:
    vismHdlcMaxFrameSize.setDescription("This object describes the maximum frame size that is allowed on this HDLC channel. This value is not configurable. The value for this object is 264. ")


class _VismHdlcLcnNum_Type(Integer32):
    """Custom type vismHdlcLcnNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(131, 510),
    )


_VismHdlcLcnNum_Type.__name__ = "Integer32"
_VismHdlcLcnNum_Object = MibTableColumn
vismHdlcLcnNum = _VismHdlcLcnNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 4),
    _VismHdlcLcnNum_Type()
)
vismHdlcLcnNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismHdlcLcnNum.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcLcnNum.setDescription("This object describes LCN(Logical Channel Number) or the PVC(Permanent Virtual Circuit) channel number with which the HDLC channel is associated with. It is applicable only for trunking applications where the CCS frames are transmitted to the other end point over an AAL5 PVC. For PRI or GR-303 applications, this is not applicable since the CCS frames in that case are backhauled to the call agent. ")
_VismHdlcXmtFrames_Type = Counter32
_VismHdlcXmtFrames_Object = MibTableColumn
vismHdlcXmtFrames = _VismHdlcXmtFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 5),
    _VismHdlcXmtFrames_Type()
)
vismHdlcXmtFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismHdlcXmtFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcXmtFrames.setDescription("This object maintains the count of HDLC frames transmitted to the HDLC channel on VISM. ")
_VismHdlcRcvFrames_Type = Counter32
_VismHdlcRcvFrames_Object = MibTableColumn
vismHdlcRcvFrames = _VismHdlcRcvFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 6),
    _VismHdlcRcvFrames_Type()
)
vismHdlcRcvFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismHdlcRcvFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcRcvFrames.setDescription("This object maintains the count of HDLC frames received from the HDLC channel on VISM. ")
_VismHdlcRcvCrcErrors_Type = Counter32
_VismHdlcRcvCrcErrors_Object = MibTableColumn
vismHdlcRcvCrcErrors = _VismHdlcRcvCrcErrors_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 7),
    _VismHdlcRcvCrcErrors_Type()
)
vismHdlcRcvCrcErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismHdlcRcvCrcErrors.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcRcvCrcErrors.setDescription("This object describes the count of HDLC frames dropped due to CRC(Cyclic Redundancy Check) errors in the frames received from the HDLC channel. ")
_VismHdlcRcvBufOverflows_Type = Counter32
_VismHdlcRcvBufOverflows_Object = MibTableColumn
vismHdlcRcvBufOverflows = _VismHdlcRcvBufOverflows_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 8),
    _VismHdlcRcvBufOverflows_Type()
)
vismHdlcRcvBufOverflows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismHdlcRcvBufOverflows.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcRcvBufOverflows.setDescription("This object describes the count of HDLC receiver buffer overflow condition. This can occur if the rate of arrival of HDLC frames from the line is more than the processing rate by the CPU. ")
_VismHdlcTxUnderflows_Type = Counter32
_VismHdlcTxUnderflows_Object = MibTableColumn
vismHdlcTxUnderflows = _VismHdlcTxUnderflows_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 9),
    _VismHdlcTxUnderflows_Type()
)
vismHdlcTxUnderflows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismHdlcTxUnderflows.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcTxUnderflows.setDescription("This object describes the count of HDLC Tx underflow condition. ")
_VismHdlcTxAbortFrames_Type = Counter32
_VismHdlcTxAbortFrames_Object = MibTableColumn
vismHdlcTxAbortFrames = _VismHdlcTxAbortFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 10),
    _VismHdlcTxAbortFrames_Type()
)
vismHdlcTxAbortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismHdlcTxAbortFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcTxAbortFrames.setDescription("This object describes the count of HDLC Abort frames transmitted. ")
_VismHdlcRxAbortFrames_Type = Counter32
_VismHdlcRxAbortFrames_Object = MibTableColumn
vismHdlcRxAbortFrames = _VismHdlcRxAbortFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 6, 1, 1, 11),
    _VismHdlcRxAbortFrames_Type()
)
vismHdlcRxAbortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismHdlcRxAbortFrames.setStatus("current")
if mibBuilder.loadTexts:
    vismHdlcRxAbortFrames.setDescription("This object describes the count of HDLC Abort frames received. ")
_CiscoVismHdlcMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVismHdlcMIBConformance = _CiscoVismHdlcMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 91, 2)
)
_CiscoVismHdlcMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVismHdlcMIBGroups = _CiscoVismHdlcMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 91, 2, 1)
)
_CiscoVismHdlcMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVismHdlcMIBCompliances = _CiscoVismHdlcMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 91, 2, 2)
)

# Managed Objects groups

ciscoVismHdlcGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 91, 2, 1, 1)
)
ciscoVismHdlcGroup.setObjects(
      *(("CISCO-VISM-HDLC-MIB", "vismHdlcChanNum"),
        ("CISCO-VISM-HDLC-MIB", "vismHdlcRowStatus"),
        ("CISCO-VISM-HDLC-MIB", "vismHdlcLcnNum"),
        ("CISCO-VISM-HDLC-MIB", "vismHdlcXmtFrames"),
        ("CISCO-VISM-HDLC-MIB", "vismHdlcRcvFrames"),
        ("CISCO-VISM-HDLC-MIB", "vismHdlcRcvCrcErrors"),
        ("CISCO-VISM-HDLC-MIB", "vismHdlcRcvBufOverflows"),
        ("CISCO-VISM-HDLC-MIB", "vismHdlcTxUnderflows"),
        ("CISCO-VISM-HDLC-MIB", "vismHdlcTxAbortFrames"),
        ("CISCO-VISM-HDLC-MIB", "vismHdlcRxAbortFrames"))
)
if mibBuilder.loadTexts:
    ciscoVismHdlcGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismHdlcGroup.setDescription("The collection of objects which are used to represent VISM HDLC module.")

ciscoVismHdlcDeprecateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 91, 2, 1, 2)
)
ciscoVismHdlcDeprecateGroup.setObjects(
    ("CISCO-VISM-HDLC-MIB", "vismHdlcMaxFrameSize")
)
if mibBuilder.loadTexts:
    ciscoVismHdlcDeprecateGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoVismHdlcDeprecateGroup.setDescription("The collection of objects that were supported earlier but deprecated now.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVismHdlcCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 91, 2, 2, 1)
)
ciscoVismHdlcCompliance.setObjects(
    ("CISCO-VISM-HDLC-MIB", "ciscoVismHdlcGroup")
)
if mibBuilder.loadTexts:
    ciscoVismHdlcCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVismHdlcCompliance.setDescription("The compliance statement for objects related to VISM HDLC module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-HDLC-MIB",
    **{"vismSigGrp": vismSigGrp,
       "vismHdlcChanTable": vismHdlcChanTable,
       "vismHdlcChanEntry": vismHdlcChanEntry,
       "vismHdlcChanNum": vismHdlcChanNum,
       "vismHdlcRowStatus": vismHdlcRowStatus,
       "vismHdlcMaxFrameSize": vismHdlcMaxFrameSize,
       "vismHdlcLcnNum": vismHdlcLcnNum,
       "vismHdlcXmtFrames": vismHdlcXmtFrames,
       "vismHdlcRcvFrames": vismHdlcRcvFrames,
       "vismHdlcRcvCrcErrors": vismHdlcRcvCrcErrors,
       "vismHdlcRcvBufOverflows": vismHdlcRcvBufOverflows,
       "vismHdlcTxUnderflows": vismHdlcTxUnderflows,
       "vismHdlcTxAbortFrames": vismHdlcTxAbortFrames,
       "vismHdlcRxAbortFrames": vismHdlcRxAbortFrames,
       "ciscoVismHdlcMIB": ciscoVismHdlcMIB,
       "ciscoVismHdlcMIBConformance": ciscoVismHdlcMIBConformance,
       "ciscoVismHdlcMIBGroups": ciscoVismHdlcMIBGroups,
       "ciscoVismHdlcGroup": ciscoVismHdlcGroup,
       "ciscoVismHdlcDeprecateGroup": ciscoVismHdlcDeprecateGroup,
       "ciscoVismHdlcMIBCompliances": ciscoVismHdlcMIBCompliances,
       "ciscoVismHdlcCompliance": ciscoVismHdlcCompliance}
)
