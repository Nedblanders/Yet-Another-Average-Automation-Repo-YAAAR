# SNMP MIB module (CISCO-FIREPOWER-AP-MACPOOL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-MACPOOL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:21:20 2026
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

(CfprApManagedObjectDn,
 CfprApManagedObjectId,
 ciscoFirepowerApMIBObjects) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-MIB",
    "CfprApManagedObjectDn",
    "CfprApManagedObjectId",
    "ciscoFirepowerApMIBObjects")

(CfprApAddressMACMask,
 CfprApMacpoolPoolAssignmentOrder,
 CfprApPolicyPolicyOwner,
 CfprApPoolElementOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApAddressMACMask",
    "CfprApMacpoolPoolAssignmentOrder",
    "CfprApPolicyPolicyOwner",
    "CfprApPoolElementOwner")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoAlarmSeverity,
 CiscoInetAddressMask,
 CiscoNetworkAddress,
 TimeIntervalSec,
 Unsigned64) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoAlarmSeverity",
    "CiscoInetAddressMask",
    "CiscoNetworkAddress",
    "TimeIntervalSec",
    "Unsigned64")

(InetAddressIPv4,
 InetAddressIPv6) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressIPv4",
    "InetAddressIPv6")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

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

(DateAndTime,
 DisplayString,
 MacAddress,
 PhysAddress,
 RowPointer,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowPointer",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

cfprApMacpoolObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49)
)
if mibBuilder.loadTexts:
    cfprApMacpoolObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApMacpoolObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApMacpoolObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApMacpoolObjects.setDescription("MIB representation of the Cisco Firepower MACPOOL management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApMacpoolAddrTable_Object = MibTable
cfprApMacpoolAddrTable = _CfprApMacpoolAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1)
)
if mibBuilder.loadTexts:
    cfprApMacpoolAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrTable.setDescription("Cisco Firepower macpool:Addr managed object table")
_CfprApMacpoolAddrEntry_Object = MibTableRow
cfprApMacpoolAddrEntry = _CfprApMacpoolAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1, 1)
)
cfprApMacpoolAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-MACPOOL-MIB", "cfprApMacpoolAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApMacpoolAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrEntry.setDescription("Entry for the cfprApMacpoolAddrTable table.")
_CfprApMacpoolAddrInstanceId_Type = CfprApManagedObjectId
_CfprApMacpoolAddrInstanceId_Object = MibTableColumn
cfprApMacpoolAddrInstanceId = _CfprApMacpoolAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1, 1, 1),
    _CfprApMacpoolAddrInstanceId_Type()
)
cfprApMacpoolAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApMacpoolAddrDn_Type = CfprApManagedObjectDn
_CfprApMacpoolAddrDn_Object = MibTableColumn
cfprApMacpoolAddrDn = _CfprApMacpoolAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1, 1, 2),
    _CfprApMacpoolAddrDn_Type()
)
cfprApMacpoolAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrDn.setDescription("Cisco Firepower macpool:Addr:dn managed object property")
_CfprApMacpoolAddrRn_Type = SnmpAdminString
_CfprApMacpoolAddrRn_Object = MibTableColumn
cfprApMacpoolAddrRn = _CfprApMacpoolAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1, 1, 3),
    _CfprApMacpoolAddrRn_Type()
)
cfprApMacpoolAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrRn.setDescription("Cisco Firepower macpool:Addr:rn managed object property")
_CfprApMacpoolAddrAssigned_Type = TruthValue
_CfprApMacpoolAddrAssigned_Object = MibTableColumn
cfprApMacpoolAddrAssigned = _CfprApMacpoolAddrAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1, 1, 4),
    _CfprApMacpoolAddrAssigned_Type()
)
cfprApMacpoolAddrAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrAssigned.setDescription("Cisco Firepower macpool:Addr:assigned managed object property")
_CfprApMacpoolAddrAssignedToDn_Type = SnmpAdminString
_CfprApMacpoolAddrAssignedToDn_Object = MibTableColumn
cfprApMacpoolAddrAssignedToDn = _CfprApMacpoolAddrAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1, 1, 5),
    _CfprApMacpoolAddrAssignedToDn_Type()
)
cfprApMacpoolAddrAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrAssignedToDn.setDescription("Cisco Firepower macpool:Addr:assignedToDn managed object property")
_CfprApMacpoolAddrGlobalAssignedCnt_Type = Gauge32
_CfprApMacpoolAddrGlobalAssignedCnt_Object = MibTableColumn
cfprApMacpoolAddrGlobalAssignedCnt = _CfprApMacpoolAddrGlobalAssignedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1, 1, 6),
    _CfprApMacpoolAddrGlobalAssignedCnt_Type()
)
cfprApMacpoolAddrGlobalAssignedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrGlobalAssignedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrGlobalAssignedCnt.setDescription("Cisco Firepower macpool:Addr:globalAssignedCnt managed object property")
_CfprApMacpoolAddrGlobalDefinedCnt_Type = Gauge32
_CfprApMacpoolAddrGlobalDefinedCnt_Object = MibTableColumn
cfprApMacpoolAddrGlobalDefinedCnt = _CfprApMacpoolAddrGlobalDefinedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1, 1, 7),
    _CfprApMacpoolAddrGlobalDefinedCnt_Type()
)
cfprApMacpoolAddrGlobalDefinedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrGlobalDefinedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrGlobalDefinedCnt.setDescription("Cisco Firepower macpool:Addr:globalDefinedCnt managed object property")
_CfprApMacpoolAddrId_Type = MacAddress
_CfprApMacpoolAddrId_Object = MibTableColumn
cfprApMacpoolAddrId = _CfprApMacpoolAddrId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1, 1, 8),
    _CfprApMacpoolAddrId_Type()
)
cfprApMacpoolAddrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrId.setDescription("Cisco Firepower macpool:Addr:id managed object property")
_CfprApMacpoolAddrOwner_Type = CfprApPoolElementOwner
_CfprApMacpoolAddrOwner_Object = MibTableColumn
cfprApMacpoolAddrOwner = _CfprApMacpoolAddrOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 1, 1, 9),
    _CfprApMacpoolAddrOwner_Type()
)
cfprApMacpoolAddrOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolAddrOwner.setDescription("Cisco Firepower macpool:Addr:owner managed object property")
_CfprApMacpoolBlockTable_Object = MibTable
cfprApMacpoolBlockTable = _CfprApMacpoolBlockTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 2)
)
if mibBuilder.loadTexts:
    cfprApMacpoolBlockTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockTable.setDescription("Cisco Firepower macpool:Block managed object table")
_CfprApMacpoolBlockEntry_Object = MibTableRow
cfprApMacpoolBlockEntry = _CfprApMacpoolBlockEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 2, 1)
)
cfprApMacpoolBlockEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-MACPOOL-MIB", "cfprApMacpoolBlockInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApMacpoolBlockEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockEntry.setDescription("Entry for the cfprApMacpoolBlockTable table.")
_CfprApMacpoolBlockInstanceId_Type = CfprApManagedObjectId
_CfprApMacpoolBlockInstanceId_Object = MibTableColumn
cfprApMacpoolBlockInstanceId = _CfprApMacpoolBlockInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 2, 1, 1),
    _CfprApMacpoolBlockInstanceId_Type()
)
cfprApMacpoolBlockInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApMacpoolBlockDn_Type = CfprApManagedObjectDn
_CfprApMacpoolBlockDn_Object = MibTableColumn
cfprApMacpoolBlockDn = _CfprApMacpoolBlockDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 2, 1, 2),
    _CfprApMacpoolBlockDn_Type()
)
cfprApMacpoolBlockDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockDn.setDescription("Cisco Firepower macpool:Block:dn managed object property")
_CfprApMacpoolBlockRn_Type = SnmpAdminString
_CfprApMacpoolBlockRn_Object = MibTableColumn
cfprApMacpoolBlockRn = _CfprApMacpoolBlockRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 2, 1, 3),
    _CfprApMacpoolBlockRn_Type()
)
cfprApMacpoolBlockRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockRn.setDescription("Cisco Firepower macpool:Block:rn managed object property")
_CfprApMacpoolBlockFrom_Type = MacAddress
_CfprApMacpoolBlockFrom_Object = MibTableColumn
cfprApMacpoolBlockFrom = _CfprApMacpoolBlockFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 2, 1, 4),
    _CfprApMacpoolBlockFrom_Type()
)
cfprApMacpoolBlockFrom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockFrom.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockFrom.setDescription("Cisco Firepower macpool:Block:from managed object property")
_CfprApMacpoolBlockTo_Type = MacAddress
_CfprApMacpoolBlockTo_Object = MibTableColumn
cfprApMacpoolBlockTo = _CfprApMacpoolBlockTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 2, 1, 5),
    _CfprApMacpoolBlockTo_Type()
)
cfprApMacpoolBlockTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockTo.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolBlockTo.setDescription("Cisco Firepower macpool:Block:to managed object property")
_CfprApMacpoolFormatTable_Object = MibTable
cfprApMacpoolFormatTable = _CfprApMacpoolFormatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 3)
)
if mibBuilder.loadTexts:
    cfprApMacpoolFormatTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatTable.setDescription("Cisco Firepower macpool:Format managed object table")
_CfprApMacpoolFormatEntry_Object = MibTableRow
cfprApMacpoolFormatEntry = _CfprApMacpoolFormatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 3, 1)
)
cfprApMacpoolFormatEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-MACPOOL-MIB", "cfprApMacpoolFormatInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApMacpoolFormatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatEntry.setDescription("Entry for the cfprApMacpoolFormatTable table.")
_CfprApMacpoolFormatInstanceId_Type = CfprApManagedObjectId
_CfprApMacpoolFormatInstanceId_Object = MibTableColumn
cfprApMacpoolFormatInstanceId = _CfprApMacpoolFormatInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 3, 1, 1),
    _CfprApMacpoolFormatInstanceId_Type()
)
cfprApMacpoolFormatInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApMacpoolFormatDn_Type = CfprApManagedObjectDn
_CfprApMacpoolFormatDn_Object = MibTableColumn
cfprApMacpoolFormatDn = _CfprApMacpoolFormatDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 3, 1, 2),
    _CfprApMacpoolFormatDn_Type()
)
cfprApMacpoolFormatDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatDn.setDescription("Cisco Firepower macpool:Format:dn managed object property")
_CfprApMacpoolFormatRn_Type = SnmpAdminString
_CfprApMacpoolFormatRn_Object = MibTableColumn
cfprApMacpoolFormatRn = _CfprApMacpoolFormatRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 3, 1, 3),
    _CfprApMacpoolFormatRn_Type()
)
cfprApMacpoolFormatRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatRn.setDescription("Cisco Firepower macpool:Format:rn managed object property")
_CfprApMacpoolFormatFormat_Type = MacAddress
_CfprApMacpoolFormatFormat_Object = MibTableColumn
cfprApMacpoolFormatFormat = _CfprApMacpoolFormatFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 3, 1, 4),
    _CfprApMacpoolFormatFormat_Type()
)
cfprApMacpoolFormatFormat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatFormat.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatFormat.setDescription("Cisco Firepower macpool:Format:format managed object property")
_CfprApMacpoolFormatMask_Type = CfprApAddressMACMask
_CfprApMacpoolFormatMask_Object = MibTableColumn
cfprApMacpoolFormatMask = _CfprApMacpoolFormatMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 3, 1, 5),
    _CfprApMacpoolFormatMask_Type()
)
cfprApMacpoolFormatMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatMask.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolFormatMask.setDescription("Cisco Firepower macpool:Format:mask managed object property")
_CfprApMacpoolPoolTable_Object = MibTable
cfprApMacpoolPoolTable = _CfprApMacpoolPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4)
)
if mibBuilder.loadTexts:
    cfprApMacpoolPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolTable.setDescription("Cisco Firepower macpool:Pool managed object table")
_CfprApMacpoolPoolEntry_Object = MibTableRow
cfprApMacpoolPoolEntry = _CfprApMacpoolPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1)
)
cfprApMacpoolPoolEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-MACPOOL-MIB", "cfprApMacpoolPoolInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApMacpoolPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolEntry.setDescription("Entry for the cfprApMacpoolPoolTable table.")
_CfprApMacpoolPoolInstanceId_Type = CfprApManagedObjectId
_CfprApMacpoolPoolInstanceId_Object = MibTableColumn
cfprApMacpoolPoolInstanceId = _CfprApMacpoolPoolInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 1),
    _CfprApMacpoolPoolInstanceId_Type()
)
cfprApMacpoolPoolInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApMacpoolPoolDn_Type = CfprApManagedObjectDn
_CfprApMacpoolPoolDn_Object = MibTableColumn
cfprApMacpoolPoolDn = _CfprApMacpoolPoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 2),
    _CfprApMacpoolPoolDn_Type()
)
cfprApMacpoolPoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolDn.setDescription("Cisco Firepower macpool:Pool:dn managed object property")
_CfprApMacpoolPoolRn_Type = SnmpAdminString
_CfprApMacpoolPoolRn_Object = MibTableColumn
cfprApMacpoolPoolRn = _CfprApMacpoolPoolRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 3),
    _CfprApMacpoolPoolRn_Type()
)
cfprApMacpoolPoolRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolRn.setDescription("Cisco Firepower macpool:Pool:rn managed object property")
_CfprApMacpoolPoolAssigned_Type = Gauge32
_CfprApMacpoolPoolAssigned_Object = MibTableColumn
cfprApMacpoolPoolAssigned = _CfprApMacpoolPoolAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 4),
    _CfprApMacpoolPoolAssigned_Type()
)
cfprApMacpoolPoolAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolAssigned.setDescription("Cisco Firepower macpool:Pool:assigned managed object property")
_CfprApMacpoolPoolAssignmentOrder_Type = CfprApMacpoolPoolAssignmentOrder
_CfprApMacpoolPoolAssignmentOrder_Object = MibTableColumn
cfprApMacpoolPoolAssignmentOrder = _CfprApMacpoolPoolAssignmentOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 5),
    _CfprApMacpoolPoolAssignmentOrder_Type()
)
cfprApMacpoolPoolAssignmentOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolAssignmentOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolAssignmentOrder.setDescription("Cisco Firepower macpool:Pool:assignmentOrder managed object property")
_CfprApMacpoolPoolDescr_Type = SnmpAdminString
_CfprApMacpoolPoolDescr_Object = MibTableColumn
cfprApMacpoolPoolDescr = _CfprApMacpoolPoolDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 6),
    _CfprApMacpoolPoolDescr_Type()
)
cfprApMacpoolPoolDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolDescr.setDescription("Cisco Firepower macpool:Pool:descr managed object property")
_CfprApMacpoolPoolIntId_Type = SnmpAdminString
_CfprApMacpoolPoolIntId_Object = MibTableColumn
cfprApMacpoolPoolIntId = _CfprApMacpoolPoolIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 7),
    _CfprApMacpoolPoolIntId_Type()
)
cfprApMacpoolPoolIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolIntId.setDescription("Cisco Firepower macpool:Pool:intId managed object property")
_CfprApMacpoolPoolName_Type = SnmpAdminString
_CfprApMacpoolPoolName_Object = MibTableColumn
cfprApMacpoolPoolName = _CfprApMacpoolPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 8),
    _CfprApMacpoolPoolName_Type()
)
cfprApMacpoolPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolName.setDescription("Cisco Firepower macpool:Pool:name managed object property")
_CfprApMacpoolPoolPolicyLevel_Type = Gauge32
_CfprApMacpoolPoolPolicyLevel_Object = MibTableColumn
cfprApMacpoolPoolPolicyLevel = _CfprApMacpoolPoolPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 9),
    _CfprApMacpoolPoolPolicyLevel_Type()
)
cfprApMacpoolPoolPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolPolicyLevel.setDescription("Cisco Firepower macpool:Pool:policyLevel managed object property")
_CfprApMacpoolPoolPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApMacpoolPoolPolicyOwner_Object = MibTableColumn
cfprApMacpoolPoolPolicyOwner = _CfprApMacpoolPoolPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 10),
    _CfprApMacpoolPoolPolicyOwner_Type()
)
cfprApMacpoolPoolPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolPolicyOwner.setDescription("Cisco Firepower macpool:Pool:policyOwner managed object property")
_CfprApMacpoolPoolSize_Type = Gauge32
_CfprApMacpoolPoolSize_Object = MibTableColumn
cfprApMacpoolPoolSize = _CfprApMacpoolPoolSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 4, 1, 11),
    _CfprApMacpoolPoolSize_Type()
)
cfprApMacpoolPoolSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolSize.setDescription("Cisco Firepower macpool:Pool:size managed object property")
_CfprApMacpoolPoolableTable_Object = MibTable
cfprApMacpoolPoolableTable = _CfprApMacpoolPoolableTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 5)
)
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableTable.setDescription("Cisco Firepower macpool:Poolable managed object table")
_CfprApMacpoolPoolableEntry_Object = MibTableRow
cfprApMacpoolPoolableEntry = _CfprApMacpoolPoolableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 5, 1)
)
cfprApMacpoolPoolableEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-MACPOOL-MIB", "cfprApMacpoolPoolableInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableEntry.setDescription("Entry for the cfprApMacpoolPoolableTable table.")
_CfprApMacpoolPoolableInstanceId_Type = CfprApManagedObjectId
_CfprApMacpoolPoolableInstanceId_Object = MibTableColumn
cfprApMacpoolPoolableInstanceId = _CfprApMacpoolPoolableInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 5, 1, 1),
    _CfprApMacpoolPoolableInstanceId_Type()
)
cfprApMacpoolPoolableInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApMacpoolPoolableDn_Type = CfprApManagedObjectDn
_CfprApMacpoolPoolableDn_Object = MibTableColumn
cfprApMacpoolPoolableDn = _CfprApMacpoolPoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 5, 1, 2),
    _CfprApMacpoolPoolableDn_Type()
)
cfprApMacpoolPoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableDn.setDescription("Cisco Firepower macpool:Poolable:dn managed object property")
_CfprApMacpoolPoolableRn_Type = SnmpAdminString
_CfprApMacpoolPoolableRn_Object = MibTableColumn
cfprApMacpoolPoolableRn = _CfprApMacpoolPoolableRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 5, 1, 3),
    _CfprApMacpoolPoolableRn_Type()
)
cfprApMacpoolPoolableRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableRn.setDescription("Cisco Firepower macpool:Poolable:rn managed object property")
_CfprApMacpoolPoolableId_Type = Unsigned64
_CfprApMacpoolPoolableId_Object = MibTableColumn
cfprApMacpoolPoolableId = _CfprApMacpoolPoolableId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 5, 1, 4),
    _CfprApMacpoolPoolableId_Type()
)
cfprApMacpoolPoolableId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolableId.setDescription("Cisco Firepower macpool:Poolable:id managed object property")
_CfprApMacpoolPoolablePoolDn_Type = SnmpAdminString
_CfprApMacpoolPoolablePoolDn_Object = MibTableColumn
cfprApMacpoolPoolablePoolDn = _CfprApMacpoolPoolablePoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 5, 1, 5),
    _CfprApMacpoolPoolablePoolDn_Type()
)
cfprApMacpoolPoolablePoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolablePoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPoolablePoolDn.setDescription("Cisco Firepower macpool:Poolable:poolDn managed object property")
_CfprApMacpoolPooledTable_Object = MibTable
cfprApMacpoolPooledTable = _CfprApMacpoolPooledTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 6)
)
if mibBuilder.loadTexts:
    cfprApMacpoolPooledTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledTable.setDescription("Cisco Firepower macpool:Pooled managed object table")
_CfprApMacpoolPooledEntry_Object = MibTableRow
cfprApMacpoolPooledEntry = _CfprApMacpoolPooledEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 6, 1)
)
cfprApMacpoolPooledEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-MACPOOL-MIB", "cfprApMacpoolPooledInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApMacpoolPooledEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledEntry.setDescription("Entry for the cfprApMacpoolPooledTable table.")
_CfprApMacpoolPooledInstanceId_Type = CfprApManagedObjectId
_CfprApMacpoolPooledInstanceId_Object = MibTableColumn
cfprApMacpoolPooledInstanceId = _CfprApMacpoolPooledInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 6, 1, 1),
    _CfprApMacpoolPooledInstanceId_Type()
)
cfprApMacpoolPooledInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApMacpoolPooledDn_Type = CfprApManagedObjectDn
_CfprApMacpoolPooledDn_Object = MibTableColumn
cfprApMacpoolPooledDn = _CfprApMacpoolPooledDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 6, 1, 2),
    _CfprApMacpoolPooledDn_Type()
)
cfprApMacpoolPooledDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledDn.setDescription("Cisco Firepower macpool:Pooled:dn managed object property")
_CfprApMacpoolPooledRn_Type = SnmpAdminString
_CfprApMacpoolPooledRn_Object = MibTableColumn
cfprApMacpoolPooledRn = _CfprApMacpoolPooledRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 6, 1, 3),
    _CfprApMacpoolPooledRn_Type()
)
cfprApMacpoolPooledRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledRn.setDescription("Cisco Firepower macpool:Pooled:rn managed object property")
_CfprApMacpoolPooledAssigned_Type = TruthValue
_CfprApMacpoolPooledAssigned_Object = MibTableColumn
cfprApMacpoolPooledAssigned = _CfprApMacpoolPooledAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 6, 1, 4),
    _CfprApMacpoolPooledAssigned_Type()
)
cfprApMacpoolPooledAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledAssigned.setDescription("Cisco Firepower macpool:Pooled:assigned managed object property")
_CfprApMacpoolPooledAssignedToDn_Type = SnmpAdminString
_CfprApMacpoolPooledAssignedToDn_Object = MibTableColumn
cfprApMacpoolPooledAssignedToDn = _CfprApMacpoolPooledAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 6, 1, 5),
    _CfprApMacpoolPooledAssignedToDn_Type()
)
cfprApMacpoolPooledAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledAssignedToDn.setDescription("Cisco Firepower macpool:Pooled:assignedToDn managed object property")
_CfprApMacpoolPooledId_Type = MacAddress
_CfprApMacpoolPooledId_Object = MibTableColumn
cfprApMacpoolPooledId = _CfprApMacpoolPooledId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 6, 1, 6),
    _CfprApMacpoolPooledId_Type()
)
cfprApMacpoolPooledId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledId.setDescription("Cisco Firepower macpool:Pooled:id managed object property")
_CfprApMacpoolPooledPoolableDn_Type = SnmpAdminString
_CfprApMacpoolPooledPoolableDn_Object = MibTableColumn
cfprApMacpoolPooledPoolableDn = _CfprApMacpoolPooledPoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 6, 1, 7),
    _CfprApMacpoolPooledPoolableDn_Type()
)
cfprApMacpoolPooledPoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledPoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledPoolableDn.setDescription("Cisco Firepower macpool:Pooled:poolableDn managed object property")
_CfprApMacpoolPooledPrevAssignedToDn_Type = SnmpAdminString
_CfprApMacpoolPooledPrevAssignedToDn_Object = MibTableColumn
cfprApMacpoolPooledPrevAssignedToDn = _CfprApMacpoolPooledPrevAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 6, 1, 8),
    _CfprApMacpoolPooledPrevAssignedToDn_Type()
)
cfprApMacpoolPooledPrevAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledPrevAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolPooledPrevAssignedToDn.setDescription("Cisco Firepower macpool:Pooled:prevAssignedToDn managed object property")
_CfprApMacpoolUniverseTable_Object = MibTable
cfprApMacpoolUniverseTable = _CfprApMacpoolUniverseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 7)
)
if mibBuilder.loadTexts:
    cfprApMacpoolUniverseTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolUniverseTable.setDescription("Cisco Firepower macpool:Universe managed object table")
_CfprApMacpoolUniverseEntry_Object = MibTableRow
cfprApMacpoolUniverseEntry = _CfprApMacpoolUniverseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 7, 1)
)
cfprApMacpoolUniverseEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-MACPOOL-MIB", "cfprApMacpoolUniverseInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApMacpoolUniverseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolUniverseEntry.setDescription("Entry for the cfprApMacpoolUniverseTable table.")
_CfprApMacpoolUniverseInstanceId_Type = CfprApManagedObjectId
_CfprApMacpoolUniverseInstanceId_Object = MibTableColumn
cfprApMacpoolUniverseInstanceId = _CfprApMacpoolUniverseInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 7, 1, 1),
    _CfprApMacpoolUniverseInstanceId_Type()
)
cfprApMacpoolUniverseInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApMacpoolUniverseInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolUniverseInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApMacpoolUniverseDn_Type = CfprApManagedObjectDn
_CfprApMacpoolUniverseDn_Object = MibTableColumn
cfprApMacpoolUniverseDn = _CfprApMacpoolUniverseDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 7, 1, 2),
    _CfprApMacpoolUniverseDn_Type()
)
cfprApMacpoolUniverseDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolUniverseDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolUniverseDn.setDescription("Cisco Firepower macpool:Universe:dn managed object property")
_CfprApMacpoolUniverseRn_Type = SnmpAdminString
_CfprApMacpoolUniverseRn_Object = MibTableColumn
cfprApMacpoolUniverseRn = _CfprApMacpoolUniverseRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 49, 7, 1, 3),
    _CfprApMacpoolUniverseRn_Type()
)
cfprApMacpoolUniverseRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApMacpoolUniverseRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApMacpoolUniverseRn.setDescription("Cisco Firepower macpool:Universe:rn managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-MACPOOL-MIB",
    **{"cfprApMacpoolObjects": cfprApMacpoolObjects,
       "cfprApMacpoolAddrTable": cfprApMacpoolAddrTable,
       "cfprApMacpoolAddrEntry": cfprApMacpoolAddrEntry,
       "cfprApMacpoolAddrInstanceId": cfprApMacpoolAddrInstanceId,
       "cfprApMacpoolAddrDn": cfprApMacpoolAddrDn,
       "cfprApMacpoolAddrRn": cfprApMacpoolAddrRn,
       "cfprApMacpoolAddrAssigned": cfprApMacpoolAddrAssigned,
       "cfprApMacpoolAddrAssignedToDn": cfprApMacpoolAddrAssignedToDn,
       "cfprApMacpoolAddrGlobalAssignedCnt": cfprApMacpoolAddrGlobalAssignedCnt,
       "cfprApMacpoolAddrGlobalDefinedCnt": cfprApMacpoolAddrGlobalDefinedCnt,
       "cfprApMacpoolAddrId": cfprApMacpoolAddrId,
       "cfprApMacpoolAddrOwner": cfprApMacpoolAddrOwner,
       "cfprApMacpoolBlockTable": cfprApMacpoolBlockTable,
       "cfprApMacpoolBlockEntry": cfprApMacpoolBlockEntry,
       "cfprApMacpoolBlockInstanceId": cfprApMacpoolBlockInstanceId,
       "cfprApMacpoolBlockDn": cfprApMacpoolBlockDn,
       "cfprApMacpoolBlockRn": cfprApMacpoolBlockRn,
       "cfprApMacpoolBlockFrom": cfprApMacpoolBlockFrom,
       "cfprApMacpoolBlockTo": cfprApMacpoolBlockTo,
       "cfprApMacpoolFormatTable": cfprApMacpoolFormatTable,
       "cfprApMacpoolFormatEntry": cfprApMacpoolFormatEntry,
       "cfprApMacpoolFormatInstanceId": cfprApMacpoolFormatInstanceId,
       "cfprApMacpoolFormatDn": cfprApMacpoolFormatDn,
       "cfprApMacpoolFormatRn": cfprApMacpoolFormatRn,
       "cfprApMacpoolFormatFormat": cfprApMacpoolFormatFormat,
       "cfprApMacpoolFormatMask": cfprApMacpoolFormatMask,
       "cfprApMacpoolPoolTable": cfprApMacpoolPoolTable,
       "cfprApMacpoolPoolEntry": cfprApMacpoolPoolEntry,
       "cfprApMacpoolPoolInstanceId": cfprApMacpoolPoolInstanceId,
       "cfprApMacpoolPoolDn": cfprApMacpoolPoolDn,
       "cfprApMacpoolPoolRn": cfprApMacpoolPoolRn,
       "cfprApMacpoolPoolAssigned": cfprApMacpoolPoolAssigned,
       "cfprApMacpoolPoolAssignmentOrder": cfprApMacpoolPoolAssignmentOrder,
       "cfprApMacpoolPoolDescr": cfprApMacpoolPoolDescr,
       "cfprApMacpoolPoolIntId": cfprApMacpoolPoolIntId,
       "cfprApMacpoolPoolName": cfprApMacpoolPoolName,
       "cfprApMacpoolPoolPolicyLevel": cfprApMacpoolPoolPolicyLevel,
       "cfprApMacpoolPoolPolicyOwner": cfprApMacpoolPoolPolicyOwner,
       "cfprApMacpoolPoolSize": cfprApMacpoolPoolSize,
       "cfprApMacpoolPoolableTable": cfprApMacpoolPoolableTable,
       "cfprApMacpoolPoolableEntry": cfprApMacpoolPoolableEntry,
       "cfprApMacpoolPoolableInstanceId": cfprApMacpoolPoolableInstanceId,
       "cfprApMacpoolPoolableDn": cfprApMacpoolPoolableDn,
       "cfprApMacpoolPoolableRn": cfprApMacpoolPoolableRn,
       "cfprApMacpoolPoolableId": cfprApMacpoolPoolableId,
       "cfprApMacpoolPoolablePoolDn": cfprApMacpoolPoolablePoolDn,
       "cfprApMacpoolPooledTable": cfprApMacpoolPooledTable,
       "cfprApMacpoolPooledEntry": cfprApMacpoolPooledEntry,
       "cfprApMacpoolPooledInstanceId": cfprApMacpoolPooledInstanceId,
       "cfprApMacpoolPooledDn": cfprApMacpoolPooledDn,
       "cfprApMacpoolPooledRn": cfprApMacpoolPooledRn,
       "cfprApMacpoolPooledAssigned": cfprApMacpoolPooledAssigned,
       "cfprApMacpoolPooledAssignedToDn": cfprApMacpoolPooledAssignedToDn,
       "cfprApMacpoolPooledId": cfprApMacpoolPooledId,
       "cfprApMacpoolPooledPoolableDn": cfprApMacpoolPooledPoolableDn,
       "cfprApMacpoolPooledPrevAssignedToDn": cfprApMacpoolPooledPrevAssignedToDn,
       "cfprApMacpoolUniverseTable": cfprApMacpoolUniverseTable,
       "cfprApMacpoolUniverseEntry": cfprApMacpoolUniverseEntry,
       "cfprApMacpoolUniverseInstanceId": cfprApMacpoolUniverseInstanceId,
       "cfprApMacpoolUniverseDn": cfprApMacpoolUniverseDn,
       "cfprApMacpoolUniverseRn": cfprApMacpoolUniverseRn}
)
