# SNMP MIB module (CISCO-WAN-SRM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-SRM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:50 2026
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

(cardSpecific,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "cardSpecific")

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

ciscoWanSrmMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 30)
)
if mibBuilder.loadTexts:
    ciscoWanSrmMIB.setRevisions(
        ("2002-08-26 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanSrmMIB.setLastUpdated("200208260000Z")
if mibBuilder.loadTexts:
    ciscoWanSrmMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanSrmMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanSrmMIB.setDescription("The MIB module for configuration of bulk distribution (de-multiplexing of traffic from higher-bandwidth to lower-bandwidth interfaces). This is used for configuring bulk distribution of T3 interfaces on T1 modules supported in MGX82xx series. Some of the T1 modules are AUSM, FRSM,CESM. This MIB module also contains info. on configuring bulk distribution of SONET interfaces(VT interfaces) on T1 Modules. SRM - Service Resource Module SRME - Service Resource Module Enhanced.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Srm3T3CnfGrp_ObjectIdentity = ObjectIdentity
srm3T3CnfGrp = _Srm3T3CnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 10)
)
_Srm3T3CnfGrpTable_Object = MibTable
srm3T3CnfGrpTable = _Srm3T3CnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 10, 1)
)
if mibBuilder.loadTexts:
    srm3T3CnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    srm3T3CnfGrpTable.setDescription("The SRM 3T3 configuration table, it is the distribution of a T3 line. ")
_Srm3T3CnfGrpEntry_Object = MibTableRow
srm3T3CnfGrpEntry = _Srm3T3CnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 10, 1, 1)
)
srm3T3CnfGrpEntry.setIndexNames(
    (0, "CISCO-WAN-SRM-MIB", "srmT3LineNum"),
    (0, "CISCO-WAN-SRM-MIB", "srmStartT1LineNum"),
)
if mibBuilder.loadTexts:
    srm3T3CnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    srm3T3CnfGrpEntry.setDescription("an entry in the T3 configuration table ")


class _SrmT3LineNum_Type(Integer32):
    """Custom type srmT3LineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3),
    )


_SrmT3LineNum_Type.__name__ = "Integer32"
_SrmT3LineNum_Object = MibTableColumn
srmT3LineNum = _SrmT3LineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 10, 1, 1, 1),
    _SrmT3LineNum_Type()
)
srmT3LineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srmT3LineNum.setStatus("current")
if mibBuilder.loadTexts:
    srmT3LineNum.setDescription("Select T3 line number. There is no default value for this object.")


class _SrmStartT1LineNum_Type(Integer32):
    """Custom type srmStartT1LineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 28),
    )


_SrmStartT1LineNum_Type.__name__ = "Integer32"
_SrmStartT1LineNum_Object = MibTableColumn
srmStartT1LineNum = _SrmStartT1LineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 10, 1, 1, 2),
    _SrmStartT1LineNum_Type()
)
srmStartT1LineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srmStartT1LineNum.setStatus("current")
if mibBuilder.loadTexts:
    srmStartT1LineNum.setDescription("The start T1 number to be affected. There is no default value for this object.")


class _SrmT1RowStatus_Type(Integer32):
    """Custom type srmT1RowStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("add", 1),
          ("delete", 2),
          ("modify", 3))
    )


_SrmT1RowStatus_Type.__name__ = "Integer32"
_SrmT1RowStatus_Object = MibTableColumn
srmT1RowStatus = _SrmT1RowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 10, 1, 1, 3),
    _SrmT1RowStatus_Type()
)
srmT1RowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srmT1RowStatus.setStatus("current")
if mibBuilder.loadTexts:
    srmT1RowStatus.setDescription("a command is used to add, delete, or modify one or more DS1 mapping. Default value is delete.")


class _SrmTargetSlotNum_Type(Integer32):
    """Custom type srmTargetSlotNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_SrmTargetSlotNum_Type.__name__ = "Integer32"
_SrmTargetSlotNum_Object = MibTableColumn
srmTargetSlotNum = _SrmTargetSlotNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 10, 1, 1, 4),
    _SrmTargetSlotNum_Type()
)
srmTargetSlotNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srmTargetSlotNum.setStatus("current")
if mibBuilder.loadTexts:
    srmTargetSlotNum.setDescription(" specify the target slot number to be linked. There is no default value for this object. For MGX8850: SRM01 services slots 1 - 6 and 9 - 14, SRM02 services slots 17 - 22 and 25 - 30 For MGX8220: SYNTAX Integer32 (5 ..14) ")


class _SrmTargetSlotLineNum_Type(Integer32):
    """Custom type srmTargetSlotLineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 8),
    )


_SrmTargetSlotLineNum_Type.__name__ = "Integer32"
_SrmTargetSlotLineNum_Object = MibTableColumn
srmTargetSlotLineNum = _SrmTargetSlotLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 10, 1, 1, 5),
    _SrmTargetSlotLineNum_Type()
)
srmTargetSlotLineNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srmTargetSlotLineNum.setStatus("current")
if mibBuilder.loadTexts:
    srmTargetSlotLineNum.setDescription("0 means not assigned. There is no default value for this object.")
_SrmeCnfGrp_ObjectIdentity = ObjectIdentity
srmeCnfGrp = _SrmeCnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 22)
)
_SrmeCnfGrpTable_Object = MibTable
srmeCnfGrpTable = _SrmeCnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 22, 1)
)
if mibBuilder.loadTexts:
    srmeCnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    srmeCnfGrpTable.setDescription("The SRME configuration table for bulk distribution of SRME lines.")
_SrmeCnfGrpEntry_Object = MibTableRow
srmeCnfGrpEntry = _SrmeCnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 22, 1, 1)
)
srmeCnfGrpEntry.setIndexNames(
    (0, "CISCO-WAN-SRM-MIB", "srmeLineNum"),
    (0, "CISCO-WAN-SRM-MIB", "srmeStartVtNum"),
)
if mibBuilder.loadTexts:
    srmeCnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    srmeCnfGrpEntry.setDescription("an entry in the SRME Distribution configuration table")


class _SrmeLineNum_Type(Integer32):
    """Custom type srmeLineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3),
    )


_SrmeLineNum_Type.__name__ = "Integer32"
_SrmeLineNum_Object = MibTableColumn
srmeLineNum = _SrmeLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 22, 1, 1, 1),
    _SrmeLineNum_Type()
)
srmeLineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srmeLineNum.setStatus("current")
if mibBuilder.loadTexts:
    srmeLineNum.setDescription("This object identifies the SRME line number. For OC3/STM1: SYNTAX Integer32 1 There is no default value for this object.")


class _SrmeStartVtNum_Type(Integer32):
    """Custom type srmeStartVtNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 84),
    )


_SrmeStartVtNum_Type.__name__ = "Integer32"
_SrmeStartVtNum_Object = MibTableColumn
srmeStartVtNum = _SrmeStartVtNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 22, 1, 1, 2),
    _SrmeStartVtNum_Type()
)
srmeStartVtNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srmeStartVtNum.setStatus("current")
if mibBuilder.loadTexts:
    srmeStartVtNum.setDescription("The start T1 or E1 number (virtual tributary) to be affected. For OC3 with T1 tributaries: SYNTAX Integer32 (1 .. 84) For STM1 with E1 tributaries: SYNTAX Integer32 (1 .. 63) There is no default value for this object.")


class _SrmeRowStatus_Type(Integer32):
    """Custom type srmeRowStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("add", 1),
          ("delete", 2),
          ("modify", 3))
    )


_SrmeRowStatus_Type.__name__ = "Integer32"
_SrmeRowStatus_Object = MibTableColumn
srmeRowStatus = _SrmeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 22, 1, 1, 3),
    _SrmeRowStatus_Type()
)
srmeRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srmeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    srmeRowStatus.setDescription("Command used to add, delete, or modify one or more T1 or E1 mappings. Only the srmeVtFramingType object can be modified once the distribution link is added. To modify all other objects, user should first delete the link and add it again. Default value is modify(3).")


class _SrmeTargetSlotNum_Type(Integer32):
    """Custom type srmeTargetSlotNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_SrmeTargetSlotNum_Type.__name__ = "Integer32"
_SrmeTargetSlotNum_Object = MibTableColumn
srmeTargetSlotNum = _SrmeTargetSlotNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 22, 1, 1, 4),
    _SrmeTargetSlotNum_Type()
)
srmeTargetSlotNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srmeTargetSlotNum.setStatus("current")
if mibBuilder.loadTexts:
    srmeTargetSlotNum.setDescription("This object specifies the target slot number to be linked. There is no default value for this object. For MGX8x50: SRM01 services slots 1 - 6 and 9 - 14, SRM02 services slots 17 - 22 and 25 - 30 For MGX8x30: service slots 3-6 and 10-13.")


class _SrmeTargetSlotLineNum_Type(Integer32):
    """Custom type srmeTargetSlotLineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 8),
    )


_SrmeTargetSlotLineNum_Type.__name__ = "Integer32"
_SrmeTargetSlotLineNum_Object = MibTableColumn
srmeTargetSlotLineNum = _SrmeTargetSlotLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 22, 1, 1, 5),
    _SrmeTargetSlotLineNum_Type()
)
srmeTargetSlotLineNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srmeTargetSlotLineNum.setStatus("current")
if mibBuilder.loadTexts:
    srmeTargetSlotLineNum.setDescription("Specify the target slot's line to be linked. The value zero means, the target line number is not assigned. There is no default value for this object.")


class _SrmeVtFramingType_Type(Integer32):
    """Custom type srmeVtFramingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("sf", 2),
          ("esf", 3))
    )


_SrmeVtFramingType_Type.__name__ = "Integer32"
_SrmeVtFramingType_Object = MibTableColumn
srmeVtFramingType = _SrmeVtFramingType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 22, 1, 1, 6),
    _SrmeVtFramingType_Type()
)
srmeVtFramingType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srmeVtFramingType.setStatus("current")
if mibBuilder.loadTexts:
    srmeVtFramingType.setDescription("Specifies the Framing Type of the target slot line. This is applicable only if the target module is a T1 Service Module and byte sync mapping is used on SRME. Not applicable to E1 Service Modules. sf: Superframe or D4 esf: Extended Superframe. Default is 'esf' if SRME lines are configured for byte-synchronous mapping, Else, the default is notApplicable.")
_CiscoWanSrmMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanSrmMIBConformance = _CiscoWanSrmMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 30, 2)
)
_CiscoWanSrmMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanSrmMIBGroups = _CiscoWanSrmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 30, 2, 1)
)
_CiscoWanSrmMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanSrmMIBCompliances = _CiscoWanSrmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 30, 2, 2)
)

# Managed Objects groups

ciscoWanSrmConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 30, 2, 1, 1)
)
ciscoWanSrmConfGroup.setObjects(
      *(("CISCO-WAN-SRM-MIB", "srmT3LineNum"),
        ("CISCO-WAN-SRM-MIB", "srmStartT1LineNum"),
        ("CISCO-WAN-SRM-MIB", "srmT1RowStatus"),
        ("CISCO-WAN-SRM-MIB", "srmTargetSlotNum"),
        ("CISCO-WAN-SRM-MIB", "srmTargetSlotLineNum"))
)
if mibBuilder.loadTexts:
    ciscoWanSrmConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanSrmConfGroup.setDescription("The collection of objects which are used for configuring bulk distribution for SRM module.")

ciscoWanSrmeConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 30, 2, 1, 2)
)
ciscoWanSrmeConfGroup.setObjects(
      *(("CISCO-WAN-SRM-MIB", "srmeLineNum"),
        ("CISCO-WAN-SRM-MIB", "srmeStartVtNum"),
        ("CISCO-WAN-SRM-MIB", "srmeRowStatus"),
        ("CISCO-WAN-SRM-MIB", "srmeTargetSlotNum"),
        ("CISCO-WAN-SRM-MIB", "srmeTargetSlotLineNum"),
        ("CISCO-WAN-SRM-MIB", "srmeVtFramingType"))
)
if mibBuilder.loadTexts:
    ciscoWanSrmeConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanSrmeConfGroup.setDescription("The collection of objects which are used for configuring bulk distribution for SRM-E module.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanSrmCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 30, 2, 2, 1)
)
ciscoWanSrmCompliance.setObjects(
      *(("CISCO-WAN-SRM-MIB", "ciscoWanSrmConfGroup"),
        ("CISCO-WAN-SRM-MIB", "ciscoWanSrmeConfGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanSrmCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanSrmCompliance.setDescription("The compliance statement for objects related to SRM MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-SRM-MIB",
    **{"srm3T3CnfGrp": srm3T3CnfGrp,
       "srm3T3CnfGrpTable": srm3T3CnfGrpTable,
       "srm3T3CnfGrpEntry": srm3T3CnfGrpEntry,
       "srmT3LineNum": srmT3LineNum,
       "srmStartT1LineNum": srmStartT1LineNum,
       "srmT1RowStatus": srmT1RowStatus,
       "srmTargetSlotNum": srmTargetSlotNum,
       "srmTargetSlotLineNum": srmTargetSlotLineNum,
       "srmeCnfGrp": srmeCnfGrp,
       "srmeCnfGrpTable": srmeCnfGrpTable,
       "srmeCnfGrpEntry": srmeCnfGrpEntry,
       "srmeLineNum": srmeLineNum,
       "srmeStartVtNum": srmeStartVtNum,
       "srmeRowStatus": srmeRowStatus,
       "srmeTargetSlotNum": srmeTargetSlotNum,
       "srmeTargetSlotLineNum": srmeTargetSlotLineNum,
       "srmeVtFramingType": srmeVtFramingType,
       "ciscoWanSrmMIB": ciscoWanSrmMIB,
       "ciscoWanSrmMIBConformance": ciscoWanSrmMIBConformance,
       "ciscoWanSrmMIBGroups": ciscoWanSrmMIBGroups,
       "ciscoWanSrmConfGroup": ciscoWanSrmConfGroup,
       "ciscoWanSrmeConfGroup": ciscoWanSrmeConfGroup,
       "ciscoWanSrmMIBCompliances": ciscoWanSrmMIBCompliances,
       "ciscoWanSrmCompliance": ciscoWanSrmCompliance}
)
