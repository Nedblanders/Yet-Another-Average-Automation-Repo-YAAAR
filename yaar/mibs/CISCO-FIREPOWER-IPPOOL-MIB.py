# SNMP MIB module (CISCO-FIREPOWER-IPPOOL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-IPPOOL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:25:43 2026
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

(CfprManagedObjectDn,
 CfprManagedObjectId,
 ciscoFirepowerMIBObjects) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-MIB",
    "CfprManagedObjectDn",
    "CfprManagedObjectId",
    "ciscoFirepowerMIBObjects")

(CfprIppoolDHCPMode,
 CfprIppoolManagementMode,
 CfprIppoolNetBIOSMode,
 CfprIppoolPoolAssignmentOrder,
 CfprPolicyPolicyOwner,
 CfprPoolElementOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprIppoolDHCPMode",
    "CfprIppoolManagementMode",
    "CfprIppoolNetBIOSMode",
    "CfprIppoolPoolAssignmentOrder",
    "CfprPolicyPolicyOwner",
    "CfprPoolElementOwner")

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

cfprIppoolObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41)
)
if mibBuilder.loadTexts:
    cfprIppoolObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprIppoolObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprIppoolObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprIppoolObjects.setDescription("MIB representation of the Cisco Firepower IPPOOL management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprIppoolAddrTable_Object = MibTable
cfprIppoolAddrTable = _CfprIppoolAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1)
)
if mibBuilder.loadTexts:
    cfprIppoolAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrTable.setDescription("Cisco Firepower ippool:Addr managed object table")
_CfprIppoolAddrEntry_Object = MibTableRow
cfprIppoolAddrEntry = _CfprIppoolAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1, 1)
)
cfprIppoolAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IPPOOL-MIB", "cfprIppoolAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprIppoolAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrEntry.setDescription("Entry for the cfprIppoolAddrTable table.")
_CfprIppoolAddrInstanceId_Type = CfprManagedObjectId
_CfprIppoolAddrInstanceId_Object = MibTableColumn
cfprIppoolAddrInstanceId = _CfprIppoolAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1, 1, 1),
    _CfprIppoolAddrInstanceId_Type()
)
cfprIppoolAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprIppoolAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprIppoolAddrDn_Type = CfprManagedObjectDn
_CfprIppoolAddrDn_Object = MibTableColumn
cfprIppoolAddrDn = _CfprIppoolAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1, 1, 2),
    _CfprIppoolAddrDn_Type()
)
cfprIppoolAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrDn.setDescription("Cisco Firepower ippool:Addr:dn managed object property")
_CfprIppoolAddrRn_Type = SnmpAdminString
_CfprIppoolAddrRn_Object = MibTableColumn
cfprIppoolAddrRn = _CfprIppoolAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1, 1, 3),
    _CfprIppoolAddrRn_Type()
)
cfprIppoolAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrRn.setDescription("Cisco Firepower ippool:Addr:rn managed object property")
_CfprIppoolAddrAssigned_Type = TruthValue
_CfprIppoolAddrAssigned_Object = MibTableColumn
cfprIppoolAddrAssigned = _CfprIppoolAddrAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1, 1, 4),
    _CfprIppoolAddrAssigned_Type()
)
cfprIppoolAddrAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolAddrAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrAssigned.setDescription("Cisco Firepower ippool:Addr:assigned managed object property")
_CfprIppoolAddrAssignedToDn_Type = SnmpAdminString
_CfprIppoolAddrAssignedToDn_Object = MibTableColumn
cfprIppoolAddrAssignedToDn = _CfprIppoolAddrAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1, 1, 5),
    _CfprIppoolAddrAssignedToDn_Type()
)
cfprIppoolAddrAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolAddrAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrAssignedToDn.setDescription("Cisco Firepower ippool:Addr:assignedToDn managed object property")
_CfprIppoolAddrGlobalAssignedCnt_Type = Gauge32
_CfprIppoolAddrGlobalAssignedCnt_Object = MibTableColumn
cfprIppoolAddrGlobalAssignedCnt = _CfprIppoolAddrGlobalAssignedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1, 1, 6),
    _CfprIppoolAddrGlobalAssignedCnt_Type()
)
cfprIppoolAddrGlobalAssignedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolAddrGlobalAssignedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrGlobalAssignedCnt.setDescription("Cisco Firepower ippool:Addr:globalAssignedCnt managed object property")
_CfprIppoolAddrGlobalDefinedCnt_Type = Gauge32
_CfprIppoolAddrGlobalDefinedCnt_Object = MibTableColumn
cfprIppoolAddrGlobalDefinedCnt = _CfprIppoolAddrGlobalDefinedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1, 1, 7),
    _CfprIppoolAddrGlobalDefinedCnt_Type()
)
cfprIppoolAddrGlobalDefinedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolAddrGlobalDefinedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrGlobalDefinedCnt.setDescription("Cisco Firepower ippool:Addr:globalDefinedCnt managed object property")
_CfprIppoolAddrId_Type = InetAddressIPv4
_CfprIppoolAddrId_Object = MibTableColumn
cfprIppoolAddrId = _CfprIppoolAddrId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1, 1, 8),
    _CfprIppoolAddrId_Type()
)
cfprIppoolAddrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolAddrId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrId.setDescription("Cisco Firepower ippool:Addr:id managed object property")
_CfprIppoolAddrOwner_Type = CfprPoolElementOwner
_CfprIppoolAddrOwner_Object = MibTableColumn
cfprIppoolAddrOwner = _CfprIppoolAddrOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 1, 1, 9),
    _CfprIppoolAddrOwner_Type()
)
cfprIppoolAddrOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolAddrOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolAddrOwner.setDescription("Cisco Firepower ippool:Addr:owner managed object property")
_CfprIppoolBlockTable_Object = MibTable
cfprIppoolBlockTable = _CfprIppoolBlockTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2)
)
if mibBuilder.loadTexts:
    cfprIppoolBlockTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockTable.setDescription("Cisco Firepower ippool:Block managed object table")
_CfprIppoolBlockEntry_Object = MibTableRow
cfprIppoolBlockEntry = _CfprIppoolBlockEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2, 1)
)
cfprIppoolBlockEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IPPOOL-MIB", "cfprIppoolBlockInstanceId"),
)
if mibBuilder.loadTexts:
    cfprIppoolBlockEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockEntry.setDescription("Entry for the cfprIppoolBlockTable table.")
_CfprIppoolBlockInstanceId_Type = CfprManagedObjectId
_CfprIppoolBlockInstanceId_Object = MibTableColumn
cfprIppoolBlockInstanceId = _CfprIppoolBlockInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2, 1, 1),
    _CfprIppoolBlockInstanceId_Type()
)
cfprIppoolBlockInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprIppoolBlockInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockInstanceId.setDescription("Instance identifier of the managed object.")
_CfprIppoolBlockDn_Type = CfprManagedObjectDn
_CfprIppoolBlockDn_Object = MibTableColumn
cfprIppoolBlockDn = _CfprIppoolBlockDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2, 1, 2),
    _CfprIppoolBlockDn_Type()
)
cfprIppoolBlockDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolBlockDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockDn.setDescription("Cisco Firepower ippool:Block:dn managed object property")
_CfprIppoolBlockRn_Type = SnmpAdminString
_CfprIppoolBlockRn_Object = MibTableColumn
cfprIppoolBlockRn = _CfprIppoolBlockRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2, 1, 3),
    _CfprIppoolBlockRn_Type()
)
cfprIppoolBlockRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolBlockRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockRn.setDescription("Cisco Firepower ippool:Block:rn managed object property")
_CfprIppoolBlockDefGw_Type = InetAddressIPv4
_CfprIppoolBlockDefGw_Object = MibTableColumn
cfprIppoolBlockDefGw = _CfprIppoolBlockDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2, 1, 4),
    _CfprIppoolBlockDefGw_Type()
)
cfprIppoolBlockDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolBlockDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockDefGw.setDescription("Cisco Firepower ippool:Block:defGw managed object property")
_CfprIppoolBlockFrom_Type = InetAddressIPv4
_CfprIppoolBlockFrom_Object = MibTableColumn
cfprIppoolBlockFrom = _CfprIppoolBlockFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2, 1, 5),
    _CfprIppoolBlockFrom_Type()
)
cfprIppoolBlockFrom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolBlockFrom.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockFrom.setDescription("Cisco Firepower ippool:Block:from managed object property")
_CfprIppoolBlockPrimDns_Type = InetAddressIPv4
_CfprIppoolBlockPrimDns_Object = MibTableColumn
cfprIppoolBlockPrimDns = _CfprIppoolBlockPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2, 1, 6),
    _CfprIppoolBlockPrimDns_Type()
)
cfprIppoolBlockPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolBlockPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockPrimDns.setDescription("Cisco Firepower ippool:Block:primDns managed object property")
_CfprIppoolBlockSecDns_Type = InetAddressIPv4
_CfprIppoolBlockSecDns_Object = MibTableColumn
cfprIppoolBlockSecDns = _CfprIppoolBlockSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2, 1, 7),
    _CfprIppoolBlockSecDns_Type()
)
cfprIppoolBlockSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolBlockSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockSecDns.setDescription("Cisco Firepower ippool:Block:secDns managed object property")
_CfprIppoolBlockSubnet_Type = InetAddressIPv4
_CfprIppoolBlockSubnet_Object = MibTableColumn
cfprIppoolBlockSubnet = _CfprIppoolBlockSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2, 1, 8),
    _CfprIppoolBlockSubnet_Type()
)
cfprIppoolBlockSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolBlockSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockSubnet.setDescription("Cisco Firepower ippool:Block:subnet managed object property")
_CfprIppoolBlockTo_Type = InetAddressIPv4
_CfprIppoolBlockTo_Object = MibTableColumn
cfprIppoolBlockTo = _CfprIppoolBlockTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 2, 1, 9),
    _CfprIppoolBlockTo_Type()
)
cfprIppoolBlockTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolBlockTo.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolBlockTo.setDescription("Cisco Firepower ippool:Block:to managed object property")
_CfprIppoolIpV6AddrTable_Object = MibTable
cfprIppoolIpV6AddrTable = _CfprIppoolIpV6AddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3)
)
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrTable.setDescription("Cisco Firepower ippool:IpV6Addr managed object table")
_CfprIppoolIpV6AddrEntry_Object = MibTableRow
cfprIppoolIpV6AddrEntry = _CfprIppoolIpV6AddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3, 1)
)
cfprIppoolIpV6AddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IPPOOL-MIB", "cfprIppoolIpV6AddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrEntry.setDescription("Entry for the cfprIppoolIpV6AddrTable table.")
_CfprIppoolIpV6AddrInstanceId_Type = CfprManagedObjectId
_CfprIppoolIpV6AddrInstanceId_Object = MibTableColumn
cfprIppoolIpV6AddrInstanceId = _CfprIppoolIpV6AddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3, 1, 1),
    _CfprIppoolIpV6AddrInstanceId_Type()
)
cfprIppoolIpV6AddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprIppoolIpV6AddrDn_Type = CfprManagedObjectDn
_CfprIppoolIpV6AddrDn_Object = MibTableColumn
cfprIppoolIpV6AddrDn = _CfprIppoolIpV6AddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3, 1, 2),
    _CfprIppoolIpV6AddrDn_Type()
)
cfprIppoolIpV6AddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrDn.setDescription("Cisco Firepower ippool:IpV6Addr:dn managed object property")
_CfprIppoolIpV6AddrRn_Type = SnmpAdminString
_CfprIppoolIpV6AddrRn_Object = MibTableColumn
cfprIppoolIpV6AddrRn = _CfprIppoolIpV6AddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3, 1, 3),
    _CfprIppoolIpV6AddrRn_Type()
)
cfprIppoolIpV6AddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrRn.setDescription("Cisco Firepower ippool:IpV6Addr:rn managed object property")
_CfprIppoolIpV6AddrAssigned_Type = TruthValue
_CfprIppoolIpV6AddrAssigned_Object = MibTableColumn
cfprIppoolIpV6AddrAssigned = _CfprIppoolIpV6AddrAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3, 1, 4),
    _CfprIppoolIpV6AddrAssigned_Type()
)
cfprIppoolIpV6AddrAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrAssigned.setDescription("Cisco Firepower ippool:IpV6Addr:assigned managed object property")
_CfprIppoolIpV6AddrAssignedToDn_Type = SnmpAdminString
_CfprIppoolIpV6AddrAssignedToDn_Object = MibTableColumn
cfprIppoolIpV6AddrAssignedToDn = _CfprIppoolIpV6AddrAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3, 1, 5),
    _CfprIppoolIpV6AddrAssignedToDn_Type()
)
cfprIppoolIpV6AddrAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrAssignedToDn.setDescription("Cisco Firepower ippool:IpV6Addr:assignedToDn managed object property")
_CfprIppoolIpV6AddrGlobalAssignedCnt_Type = Gauge32
_CfprIppoolIpV6AddrGlobalAssignedCnt_Object = MibTableColumn
cfprIppoolIpV6AddrGlobalAssignedCnt = _CfprIppoolIpV6AddrGlobalAssignedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3, 1, 6),
    _CfprIppoolIpV6AddrGlobalAssignedCnt_Type()
)
cfprIppoolIpV6AddrGlobalAssignedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrGlobalAssignedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrGlobalAssignedCnt.setDescription("Cisco Firepower ippool:IpV6Addr:globalAssignedCnt managed object property")
_CfprIppoolIpV6AddrGlobalDefinedCnt_Type = Gauge32
_CfprIppoolIpV6AddrGlobalDefinedCnt_Object = MibTableColumn
cfprIppoolIpV6AddrGlobalDefinedCnt = _CfprIppoolIpV6AddrGlobalDefinedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3, 1, 7),
    _CfprIppoolIpV6AddrGlobalDefinedCnt_Type()
)
cfprIppoolIpV6AddrGlobalDefinedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrGlobalDefinedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrGlobalDefinedCnt.setDescription("Cisco Firepower ippool:IpV6Addr:globalDefinedCnt managed object property")
_CfprIppoolIpV6AddrId_Type = InetAddressIPv6
_CfprIppoolIpV6AddrId_Object = MibTableColumn
cfprIppoolIpV6AddrId = _CfprIppoolIpV6AddrId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3, 1, 8),
    _CfprIppoolIpV6AddrId_Type()
)
cfprIppoolIpV6AddrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrId.setDescription("Cisco Firepower ippool:IpV6Addr:id managed object property")
_CfprIppoolIpV6AddrOwner_Type = CfprPoolElementOwner
_CfprIppoolIpV6AddrOwner_Object = MibTableColumn
cfprIppoolIpV6AddrOwner = _CfprIppoolIpV6AddrOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 3, 1, 9),
    _CfprIppoolIpV6AddrOwner_Type()
)
cfprIppoolIpV6AddrOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6AddrOwner.setDescription("Cisco Firepower ippool:IpV6Addr:owner managed object property")
_CfprIppoolIpV6BlockTable_Object = MibTable
cfprIppoolIpV6BlockTable = _CfprIppoolIpV6BlockTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4)
)
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockTable.setDescription("Cisco Firepower ippool:IpV6Block managed object table")
_CfprIppoolIpV6BlockEntry_Object = MibTableRow
cfprIppoolIpV6BlockEntry = _CfprIppoolIpV6BlockEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4, 1)
)
cfprIppoolIpV6BlockEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IPPOOL-MIB", "cfprIppoolIpV6BlockInstanceId"),
)
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockEntry.setDescription("Entry for the cfprIppoolIpV6BlockTable table.")
_CfprIppoolIpV6BlockInstanceId_Type = CfprManagedObjectId
_CfprIppoolIpV6BlockInstanceId_Object = MibTableColumn
cfprIppoolIpV6BlockInstanceId = _CfprIppoolIpV6BlockInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4, 1, 1),
    _CfprIppoolIpV6BlockInstanceId_Type()
)
cfprIppoolIpV6BlockInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockInstanceId.setDescription("Instance identifier of the managed object.")
_CfprIppoolIpV6BlockDn_Type = CfprManagedObjectDn
_CfprIppoolIpV6BlockDn_Object = MibTableColumn
cfprIppoolIpV6BlockDn = _CfprIppoolIpV6BlockDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4, 1, 2),
    _CfprIppoolIpV6BlockDn_Type()
)
cfprIppoolIpV6BlockDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockDn.setDescription("Cisco Firepower ippool:IpV6Block:dn managed object property")
_CfprIppoolIpV6BlockRn_Type = SnmpAdminString
_CfprIppoolIpV6BlockRn_Object = MibTableColumn
cfprIppoolIpV6BlockRn = _CfprIppoolIpV6BlockRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4, 1, 3),
    _CfprIppoolIpV6BlockRn_Type()
)
cfprIppoolIpV6BlockRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockRn.setDescription("Cisco Firepower ippool:IpV6Block:rn managed object property")
_CfprIppoolIpV6BlockDefGw_Type = InetAddressIPv6
_CfprIppoolIpV6BlockDefGw_Object = MibTableColumn
cfprIppoolIpV6BlockDefGw = _CfprIppoolIpV6BlockDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4, 1, 4),
    _CfprIppoolIpV6BlockDefGw_Type()
)
cfprIppoolIpV6BlockDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockDefGw.setDescription("Cisco Firepower ippool:IpV6Block:defGw managed object property")
_CfprIppoolIpV6BlockFrom_Type = InetAddressIPv6
_CfprIppoolIpV6BlockFrom_Object = MibTableColumn
cfprIppoolIpV6BlockFrom = _CfprIppoolIpV6BlockFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4, 1, 5),
    _CfprIppoolIpV6BlockFrom_Type()
)
cfprIppoolIpV6BlockFrom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockFrom.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockFrom.setDescription("Cisco Firepower ippool:IpV6Block:from managed object property")
_CfprIppoolIpV6BlockPrefix_Type = Gauge32
_CfprIppoolIpV6BlockPrefix_Object = MibTableColumn
cfprIppoolIpV6BlockPrefix = _CfprIppoolIpV6BlockPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4, 1, 6),
    _CfprIppoolIpV6BlockPrefix_Type()
)
cfprIppoolIpV6BlockPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockPrefix.setDescription("Cisco Firepower ippool:IpV6Block:prefix managed object property")
_CfprIppoolIpV6BlockPrimDns_Type = InetAddressIPv6
_CfprIppoolIpV6BlockPrimDns_Object = MibTableColumn
cfprIppoolIpV6BlockPrimDns = _CfprIppoolIpV6BlockPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4, 1, 7),
    _CfprIppoolIpV6BlockPrimDns_Type()
)
cfprIppoolIpV6BlockPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockPrimDns.setDescription("Cisco Firepower ippool:IpV6Block:primDns managed object property")
_CfprIppoolIpV6BlockSecDns_Type = InetAddressIPv6
_CfprIppoolIpV6BlockSecDns_Object = MibTableColumn
cfprIppoolIpV6BlockSecDns = _CfprIppoolIpV6BlockSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4, 1, 8),
    _CfprIppoolIpV6BlockSecDns_Type()
)
cfprIppoolIpV6BlockSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockSecDns.setDescription("Cisco Firepower ippool:IpV6Block:secDns managed object property")
_CfprIppoolIpV6BlockTo_Type = InetAddressIPv6
_CfprIppoolIpV6BlockTo_Object = MibTableColumn
cfprIppoolIpV6BlockTo = _CfprIppoolIpV6BlockTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 4, 1, 9),
    _CfprIppoolIpV6BlockTo_Type()
)
cfprIppoolIpV6BlockTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockTo.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6BlockTo.setDescription("Cisco Firepower ippool:IpV6Block:to managed object property")
_CfprIppoolIpV6PooledTable_Object = MibTable
cfprIppoolIpV6PooledTable = _CfprIppoolIpV6PooledTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5)
)
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledTable.setDescription("Cisco Firepower ippool:IpV6Pooled managed object table")
_CfprIppoolIpV6PooledEntry_Object = MibTableRow
cfprIppoolIpV6PooledEntry = _CfprIppoolIpV6PooledEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1)
)
cfprIppoolIpV6PooledEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IPPOOL-MIB", "cfprIppoolIpV6PooledInstanceId"),
)
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledEntry.setDescription("Entry for the cfprIppoolIpV6PooledTable table.")
_CfprIppoolIpV6PooledInstanceId_Type = CfprManagedObjectId
_CfprIppoolIpV6PooledInstanceId_Object = MibTableColumn
cfprIppoolIpV6PooledInstanceId = _CfprIppoolIpV6PooledInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 1),
    _CfprIppoolIpV6PooledInstanceId_Type()
)
cfprIppoolIpV6PooledInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledInstanceId.setDescription("Instance identifier of the managed object.")
_CfprIppoolIpV6PooledDn_Type = CfprManagedObjectDn
_CfprIppoolIpV6PooledDn_Object = MibTableColumn
cfprIppoolIpV6PooledDn = _CfprIppoolIpV6PooledDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 2),
    _CfprIppoolIpV6PooledDn_Type()
)
cfprIppoolIpV6PooledDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledDn.setDescription("Cisco Firepower ippool:IpV6Pooled:dn managed object property")
_CfprIppoolIpV6PooledRn_Type = SnmpAdminString
_CfprIppoolIpV6PooledRn_Object = MibTableColumn
cfprIppoolIpV6PooledRn = _CfprIppoolIpV6PooledRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 3),
    _CfprIppoolIpV6PooledRn_Type()
)
cfprIppoolIpV6PooledRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledRn.setDescription("Cisco Firepower ippool:IpV6Pooled:rn managed object property")
_CfprIppoolIpV6PooledAssigned_Type = TruthValue
_CfprIppoolIpV6PooledAssigned_Object = MibTableColumn
cfprIppoolIpV6PooledAssigned = _CfprIppoolIpV6PooledAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 4),
    _CfprIppoolIpV6PooledAssigned_Type()
)
cfprIppoolIpV6PooledAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledAssigned.setDescription("Cisco Firepower ippool:IpV6Pooled:assigned managed object property")
_CfprIppoolIpV6PooledAssignedToDn_Type = SnmpAdminString
_CfprIppoolIpV6PooledAssignedToDn_Object = MibTableColumn
cfprIppoolIpV6PooledAssignedToDn = _CfprIppoolIpV6PooledAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 5),
    _CfprIppoolIpV6PooledAssignedToDn_Type()
)
cfprIppoolIpV6PooledAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledAssignedToDn.setDescription("Cisco Firepower ippool:IpV6Pooled:assignedToDn managed object property")
_CfprIppoolIpV6PooledDefGw_Type = InetAddressIPv6
_CfprIppoolIpV6PooledDefGw_Object = MibTableColumn
cfprIppoolIpV6PooledDefGw = _CfprIppoolIpV6PooledDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 6),
    _CfprIppoolIpV6PooledDefGw_Type()
)
cfprIppoolIpV6PooledDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledDefGw.setDescription("Cisco Firepower ippool:IpV6Pooled:defGw managed object property")
_CfprIppoolIpV6PooledId_Type = InetAddressIPv6
_CfprIppoolIpV6PooledId_Object = MibTableColumn
cfprIppoolIpV6PooledId = _CfprIppoolIpV6PooledId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 7),
    _CfprIppoolIpV6PooledId_Type()
)
cfprIppoolIpV6PooledId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledId.setDescription("Cisco Firepower ippool:IpV6Pooled:id managed object property")
_CfprIppoolIpV6PooledPoolableDn_Type = SnmpAdminString
_CfprIppoolIpV6PooledPoolableDn_Object = MibTableColumn
cfprIppoolIpV6PooledPoolableDn = _CfprIppoolIpV6PooledPoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 8),
    _CfprIppoolIpV6PooledPoolableDn_Type()
)
cfprIppoolIpV6PooledPoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledPoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledPoolableDn.setDescription("Cisco Firepower ippool:IpV6Pooled:poolableDn managed object property")
_CfprIppoolIpV6PooledPrefix_Type = Gauge32
_CfprIppoolIpV6PooledPrefix_Object = MibTableColumn
cfprIppoolIpV6PooledPrefix = _CfprIppoolIpV6PooledPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 9),
    _CfprIppoolIpV6PooledPrefix_Type()
)
cfprIppoolIpV6PooledPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledPrefix.setDescription("Cisco Firepower ippool:IpV6Pooled:prefix managed object property")
_CfprIppoolIpV6PooledPrevAssignedToDn_Type = SnmpAdminString
_CfprIppoolIpV6PooledPrevAssignedToDn_Object = MibTableColumn
cfprIppoolIpV6PooledPrevAssignedToDn = _CfprIppoolIpV6PooledPrevAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 10),
    _CfprIppoolIpV6PooledPrevAssignedToDn_Type()
)
cfprIppoolIpV6PooledPrevAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledPrevAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledPrevAssignedToDn.setDescription("Cisco Firepower ippool:IpV6Pooled:prevAssignedToDn managed object property")
_CfprIppoolIpV6PooledPrimDns_Type = InetAddressIPv6
_CfprIppoolIpV6PooledPrimDns_Object = MibTableColumn
cfprIppoolIpV6PooledPrimDns = _CfprIppoolIpV6PooledPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 11),
    _CfprIppoolIpV6PooledPrimDns_Type()
)
cfprIppoolIpV6PooledPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledPrimDns.setDescription("Cisco Firepower ippool:IpV6Pooled:primDns managed object property")
_CfprIppoolIpV6PooledSecDns_Type = InetAddressIPv6
_CfprIppoolIpV6PooledSecDns_Object = MibTableColumn
cfprIppoolIpV6PooledSecDns = _CfprIppoolIpV6PooledSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 5, 1, 12),
    _CfprIppoolIpV6PooledSecDns_Type()
)
cfprIppoolIpV6PooledSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolIpV6PooledSecDns.setDescription("Cisco Firepower ippool:IpV6Pooled:secDns managed object property")
_CfprIppoolPoolTable_Object = MibTable
cfprIppoolPoolTable = _CfprIppoolPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6)
)
if mibBuilder.loadTexts:
    cfprIppoolPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolTable.setDescription("Cisco Firepower ippool:Pool managed object table")
_CfprIppoolPoolEntry_Object = MibTableRow
cfprIppoolPoolEntry = _CfprIppoolPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1)
)
cfprIppoolPoolEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IPPOOL-MIB", "cfprIppoolPoolInstanceId"),
)
if mibBuilder.loadTexts:
    cfprIppoolPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolEntry.setDescription("Entry for the cfprIppoolPoolTable table.")
_CfprIppoolPoolInstanceId_Type = CfprManagedObjectId
_CfprIppoolPoolInstanceId_Object = MibTableColumn
cfprIppoolPoolInstanceId = _CfprIppoolPoolInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 1),
    _CfprIppoolPoolInstanceId_Type()
)
cfprIppoolPoolInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprIppoolPoolInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolInstanceId.setDescription("Instance identifier of the managed object.")
_CfprIppoolPoolDn_Type = CfprManagedObjectDn
_CfprIppoolPoolDn_Object = MibTableColumn
cfprIppoolPoolDn = _CfprIppoolPoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 2),
    _CfprIppoolPoolDn_Type()
)
cfprIppoolPoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolDn.setDescription("Cisco Firepower ippool:Pool:dn managed object property")
_CfprIppoolPoolRn_Type = SnmpAdminString
_CfprIppoolPoolRn_Object = MibTableColumn
cfprIppoolPoolRn = _CfprIppoolPoolRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 3),
    _CfprIppoolPoolRn_Type()
)
cfprIppoolPoolRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolRn.setDescription("Cisco Firepower ippool:Pool:rn managed object property")
_CfprIppoolPoolAssigned_Type = Gauge32
_CfprIppoolPoolAssigned_Object = MibTableColumn
cfprIppoolPoolAssigned = _CfprIppoolPoolAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 4),
    _CfprIppoolPoolAssigned_Type()
)
cfprIppoolPoolAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolAssigned.setDescription("Cisco Firepower ippool:Pool:assigned managed object property")
_CfprIppoolPoolAssignmentOrder_Type = CfprIppoolPoolAssignmentOrder
_CfprIppoolPoolAssignmentOrder_Object = MibTableColumn
cfprIppoolPoolAssignmentOrder = _CfprIppoolPoolAssignmentOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 5),
    _CfprIppoolPoolAssignmentOrder_Type()
)
cfprIppoolPoolAssignmentOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolAssignmentOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolAssignmentOrder.setDescription("Cisco Firepower ippool:Pool:assignmentOrder managed object property")
_CfprIppoolPoolDescr_Type = SnmpAdminString
_CfprIppoolPoolDescr_Object = MibTableColumn
cfprIppoolPoolDescr = _CfprIppoolPoolDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 6),
    _CfprIppoolPoolDescr_Type()
)
cfprIppoolPoolDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolDescr.setDescription("Cisco Firepower ippool:Pool:descr managed object property")
_CfprIppoolPoolExtManaged_Type = CfprIppoolManagementMode
_CfprIppoolPoolExtManaged_Object = MibTableColumn
cfprIppoolPoolExtManaged = _CfprIppoolPoolExtManaged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 7),
    _CfprIppoolPoolExtManaged_Type()
)
cfprIppoolPoolExtManaged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolExtManaged.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolExtManaged.setDescription("Cisco Firepower ippool:Pool:extManaged managed object property")
_CfprIppoolPoolGuid_Type = SnmpAdminString
_CfprIppoolPoolGuid_Object = MibTableColumn
cfprIppoolPoolGuid = _CfprIppoolPoolGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 8),
    _CfprIppoolPoolGuid_Type()
)
cfprIppoolPoolGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolGuid.setDescription("Cisco Firepower ippool:Pool:guid managed object property")
_CfprIppoolPoolIntId_Type = SnmpAdminString
_CfprIppoolPoolIntId_Object = MibTableColumn
cfprIppoolPoolIntId = _CfprIppoolPoolIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 9),
    _CfprIppoolPoolIntId_Type()
)
cfprIppoolPoolIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolIntId.setDescription("Cisco Firepower ippool:Pool:intId managed object property")
_CfprIppoolPoolIsNetBIOSEnabled_Type = CfprIppoolNetBIOSMode
_CfprIppoolPoolIsNetBIOSEnabled_Object = MibTableColumn
cfprIppoolPoolIsNetBIOSEnabled = _CfprIppoolPoolIsNetBIOSEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 10),
    _CfprIppoolPoolIsNetBIOSEnabled_Type()
)
cfprIppoolPoolIsNetBIOSEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolIsNetBIOSEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolIsNetBIOSEnabled.setDescription("Cisco Firepower ippool:Pool:isNetBIOSEnabled managed object property")
_CfprIppoolPoolName_Type = SnmpAdminString
_CfprIppoolPoolName_Object = MibTableColumn
cfprIppoolPoolName = _CfprIppoolPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 11),
    _CfprIppoolPoolName_Type()
)
cfprIppoolPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolName.setDescription("Cisco Firepower ippool:Pool:name managed object property")
_CfprIppoolPoolPolicyLevel_Type = Gauge32
_CfprIppoolPoolPolicyLevel_Object = MibTableColumn
cfprIppoolPoolPolicyLevel = _CfprIppoolPoolPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 12),
    _CfprIppoolPoolPolicyLevel_Type()
)
cfprIppoolPoolPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolPolicyLevel.setDescription("Cisco Firepower ippool:Pool:policyLevel managed object property")
_CfprIppoolPoolPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprIppoolPoolPolicyOwner_Object = MibTableColumn
cfprIppoolPoolPolicyOwner = _CfprIppoolPoolPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 13),
    _CfprIppoolPoolPolicyOwner_Type()
)
cfprIppoolPoolPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolPolicyOwner.setDescription("Cisco Firepower ippool:Pool:policyOwner managed object property")
_CfprIppoolPoolSize_Type = Gauge32
_CfprIppoolPoolSize_Object = MibTableColumn
cfprIppoolPoolSize = _CfprIppoolPoolSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 14),
    _CfprIppoolPoolSize_Type()
)
cfprIppoolPoolSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolSize.setDescription("Cisco Firepower ippool:Pool:size managed object property")
_CfprIppoolPoolSupportsDHCP_Type = CfprIppoolDHCPMode
_CfprIppoolPoolSupportsDHCP_Object = MibTableColumn
cfprIppoolPoolSupportsDHCP = _CfprIppoolPoolSupportsDHCP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 15),
    _CfprIppoolPoolSupportsDHCP_Type()
)
cfprIppoolPoolSupportsDHCP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolSupportsDHCP.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolSupportsDHCP.setDescription("Cisco Firepower ippool:Pool:supportsDHCP managed object property")
_CfprIppoolPoolV4Assigned_Type = Gauge32
_CfprIppoolPoolV4Assigned_Object = MibTableColumn
cfprIppoolPoolV4Assigned = _CfprIppoolPoolV4Assigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 16),
    _CfprIppoolPoolV4Assigned_Type()
)
cfprIppoolPoolV4Assigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolV4Assigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolV4Assigned.setDescription("Cisco Firepower ippool:Pool:v4Assigned managed object property")
_CfprIppoolPoolV4Size_Type = Gauge32
_CfprIppoolPoolV4Size_Object = MibTableColumn
cfprIppoolPoolV4Size = _CfprIppoolPoolV4Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 17),
    _CfprIppoolPoolV4Size_Type()
)
cfprIppoolPoolV4Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolV4Size.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolV4Size.setDescription("Cisco Firepower ippool:Pool:v4Size managed object property")
_CfprIppoolPoolV6Assigned_Type = Gauge32
_CfprIppoolPoolV6Assigned_Object = MibTableColumn
cfprIppoolPoolV6Assigned = _CfprIppoolPoolV6Assigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 18),
    _CfprIppoolPoolV6Assigned_Type()
)
cfprIppoolPoolV6Assigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolV6Assigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolV6Assigned.setDescription("Cisco Firepower ippool:Pool:v6Assigned managed object property")
_CfprIppoolPoolV6Size_Type = Gauge32
_CfprIppoolPoolV6Size_Object = MibTableColumn
cfprIppoolPoolV6Size = _CfprIppoolPoolV6Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 6, 1, 19),
    _CfprIppoolPoolV6Size_Type()
)
cfprIppoolPoolV6Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolV6Size.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolV6Size.setDescription("Cisco Firepower ippool:Pool:v6Size managed object property")
_CfprIppoolPoolableTable_Object = MibTable
cfprIppoolPoolableTable = _CfprIppoolPoolableTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 7)
)
if mibBuilder.loadTexts:
    cfprIppoolPoolableTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolableTable.setDescription("Cisco Firepower ippool:Poolable managed object table")
_CfprIppoolPoolableEntry_Object = MibTableRow
cfprIppoolPoolableEntry = _CfprIppoolPoolableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 7, 1)
)
cfprIppoolPoolableEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IPPOOL-MIB", "cfprIppoolPoolableInstanceId"),
)
if mibBuilder.loadTexts:
    cfprIppoolPoolableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolableEntry.setDescription("Entry for the cfprIppoolPoolableTable table.")
_CfprIppoolPoolableInstanceId_Type = CfprManagedObjectId
_CfprIppoolPoolableInstanceId_Object = MibTableColumn
cfprIppoolPoolableInstanceId = _CfprIppoolPoolableInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 7, 1, 1),
    _CfprIppoolPoolableInstanceId_Type()
)
cfprIppoolPoolableInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprIppoolPoolableInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolableInstanceId.setDescription("Instance identifier of the managed object.")
_CfprIppoolPoolableDn_Type = CfprManagedObjectDn
_CfprIppoolPoolableDn_Object = MibTableColumn
cfprIppoolPoolableDn = _CfprIppoolPoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 7, 1, 2),
    _CfprIppoolPoolableDn_Type()
)
cfprIppoolPoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolableDn.setDescription("Cisco Firepower ippool:Poolable:dn managed object property")
_CfprIppoolPoolableRn_Type = SnmpAdminString
_CfprIppoolPoolableRn_Object = MibTableColumn
cfprIppoolPoolableRn = _CfprIppoolPoolableRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 7, 1, 3),
    _CfprIppoolPoolableRn_Type()
)
cfprIppoolPoolableRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolableRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolableRn.setDescription("Cisco Firepower ippool:Poolable:rn managed object property")
_CfprIppoolPoolableId_Type = Unsigned64
_CfprIppoolPoolableId_Object = MibTableColumn
cfprIppoolPoolableId = _CfprIppoolPoolableId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 7, 1, 4),
    _CfprIppoolPoolableId_Type()
)
cfprIppoolPoolableId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolableId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolableId.setDescription("Cisco Firepower ippool:Poolable:id managed object property")
_CfprIppoolPoolablePoolDn_Type = SnmpAdminString
_CfprIppoolPoolablePoolDn_Object = MibTableColumn
cfprIppoolPoolablePoolDn = _CfprIppoolPoolablePoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 7, 1, 5),
    _CfprIppoolPoolablePoolDn_Type()
)
cfprIppoolPoolablePoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPoolablePoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPoolablePoolDn.setDescription("Cisco Firepower ippool:Poolable:poolDn managed object property")
_CfprIppoolPooledTable_Object = MibTable
cfprIppoolPooledTable = _CfprIppoolPooledTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8)
)
if mibBuilder.loadTexts:
    cfprIppoolPooledTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledTable.setDescription("Cisco Firepower ippool:Pooled managed object table")
_CfprIppoolPooledEntry_Object = MibTableRow
cfprIppoolPooledEntry = _CfprIppoolPooledEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1)
)
cfprIppoolPooledEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IPPOOL-MIB", "cfprIppoolPooledInstanceId"),
)
if mibBuilder.loadTexts:
    cfprIppoolPooledEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledEntry.setDescription("Entry for the cfprIppoolPooledTable table.")
_CfprIppoolPooledInstanceId_Type = CfprManagedObjectId
_CfprIppoolPooledInstanceId_Object = MibTableColumn
cfprIppoolPooledInstanceId = _CfprIppoolPooledInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 1),
    _CfprIppoolPooledInstanceId_Type()
)
cfprIppoolPooledInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprIppoolPooledInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledInstanceId.setDescription("Instance identifier of the managed object.")
_CfprIppoolPooledDn_Type = CfprManagedObjectDn
_CfprIppoolPooledDn_Object = MibTableColumn
cfprIppoolPooledDn = _CfprIppoolPooledDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 2),
    _CfprIppoolPooledDn_Type()
)
cfprIppoolPooledDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledDn.setDescription("Cisco Firepower ippool:Pooled:dn managed object property")
_CfprIppoolPooledRn_Type = SnmpAdminString
_CfprIppoolPooledRn_Object = MibTableColumn
cfprIppoolPooledRn = _CfprIppoolPooledRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 3),
    _CfprIppoolPooledRn_Type()
)
cfprIppoolPooledRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledRn.setDescription("Cisco Firepower ippool:Pooled:rn managed object property")
_CfprIppoolPooledAssigned_Type = TruthValue
_CfprIppoolPooledAssigned_Object = MibTableColumn
cfprIppoolPooledAssigned = _CfprIppoolPooledAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 4),
    _CfprIppoolPooledAssigned_Type()
)
cfprIppoolPooledAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledAssigned.setDescription("Cisco Firepower ippool:Pooled:assigned managed object property")
_CfprIppoolPooledAssignedToDn_Type = SnmpAdminString
_CfprIppoolPooledAssignedToDn_Object = MibTableColumn
cfprIppoolPooledAssignedToDn = _CfprIppoolPooledAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 5),
    _CfprIppoolPooledAssignedToDn_Type()
)
cfprIppoolPooledAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledAssignedToDn.setDescription("Cisco Firepower ippool:Pooled:assignedToDn managed object property")
_CfprIppoolPooledDefGw_Type = InetAddressIPv4
_CfprIppoolPooledDefGw_Object = MibTableColumn
cfprIppoolPooledDefGw = _CfprIppoolPooledDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 6),
    _CfprIppoolPooledDefGw_Type()
)
cfprIppoolPooledDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledDefGw.setDescription("Cisco Firepower ippool:Pooled:defGw managed object property")
_CfprIppoolPooledId_Type = InetAddressIPv4
_CfprIppoolPooledId_Object = MibTableColumn
cfprIppoolPooledId = _CfprIppoolPooledId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 7),
    _CfprIppoolPooledId_Type()
)
cfprIppoolPooledId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledId.setDescription("Cisco Firepower ippool:Pooled:id managed object property")
_CfprIppoolPooledPoolableDn_Type = SnmpAdminString
_CfprIppoolPooledPoolableDn_Object = MibTableColumn
cfprIppoolPooledPoolableDn = _CfprIppoolPooledPoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 8),
    _CfprIppoolPooledPoolableDn_Type()
)
cfprIppoolPooledPoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledPoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledPoolableDn.setDescription("Cisco Firepower ippool:Pooled:poolableDn managed object property")
_CfprIppoolPooledPrevAssignedToDn_Type = SnmpAdminString
_CfprIppoolPooledPrevAssignedToDn_Object = MibTableColumn
cfprIppoolPooledPrevAssignedToDn = _CfprIppoolPooledPrevAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 9),
    _CfprIppoolPooledPrevAssignedToDn_Type()
)
cfprIppoolPooledPrevAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledPrevAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledPrevAssignedToDn.setDescription("Cisco Firepower ippool:Pooled:prevAssignedToDn managed object property")
_CfprIppoolPooledPrimDns_Type = InetAddressIPv4
_CfprIppoolPooledPrimDns_Object = MibTableColumn
cfprIppoolPooledPrimDns = _CfprIppoolPooledPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 10),
    _CfprIppoolPooledPrimDns_Type()
)
cfprIppoolPooledPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledPrimDns.setDescription("Cisco Firepower ippool:Pooled:primDns managed object property")
_CfprIppoolPooledSecDns_Type = InetAddressIPv4
_CfprIppoolPooledSecDns_Object = MibTableColumn
cfprIppoolPooledSecDns = _CfprIppoolPooledSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 11),
    _CfprIppoolPooledSecDns_Type()
)
cfprIppoolPooledSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledSecDns.setDescription("Cisco Firepower ippool:Pooled:secDns managed object property")
_CfprIppoolPooledSubnet_Type = InetAddressIPv4
_CfprIppoolPooledSubnet_Object = MibTableColumn
cfprIppoolPooledSubnet = _CfprIppoolPooledSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 8, 1, 12),
    _CfprIppoolPooledSubnet_Type()
)
cfprIppoolPooledSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolPooledSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolPooledSubnet.setDescription("Cisco Firepower ippool:Pooled:subnet managed object property")
_CfprIppoolUniverseTable_Object = MibTable
cfprIppoolUniverseTable = _CfprIppoolUniverseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 9)
)
if mibBuilder.loadTexts:
    cfprIppoolUniverseTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolUniverseTable.setDescription("Cisco Firepower ippool:Universe managed object table")
_CfprIppoolUniverseEntry_Object = MibTableRow
cfprIppoolUniverseEntry = _CfprIppoolUniverseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 9, 1)
)
cfprIppoolUniverseEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IPPOOL-MIB", "cfprIppoolUniverseInstanceId"),
)
if mibBuilder.loadTexts:
    cfprIppoolUniverseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolUniverseEntry.setDescription("Entry for the cfprIppoolUniverseTable table.")
_CfprIppoolUniverseInstanceId_Type = CfprManagedObjectId
_CfprIppoolUniverseInstanceId_Object = MibTableColumn
cfprIppoolUniverseInstanceId = _CfprIppoolUniverseInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 9, 1, 1),
    _CfprIppoolUniverseInstanceId_Type()
)
cfprIppoolUniverseInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprIppoolUniverseInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolUniverseInstanceId.setDescription("Instance identifier of the managed object.")
_CfprIppoolUniverseDn_Type = CfprManagedObjectDn
_CfprIppoolUniverseDn_Object = MibTableColumn
cfprIppoolUniverseDn = _CfprIppoolUniverseDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 9, 1, 2),
    _CfprIppoolUniverseDn_Type()
)
cfprIppoolUniverseDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolUniverseDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolUniverseDn.setDescription("Cisco Firepower ippool:Universe:dn managed object property")
_CfprIppoolUniverseRn_Type = SnmpAdminString
_CfprIppoolUniverseRn_Object = MibTableColumn
cfprIppoolUniverseRn = _CfprIppoolUniverseRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 41, 9, 1, 3),
    _CfprIppoolUniverseRn_Type()
)
cfprIppoolUniverseRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprIppoolUniverseRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprIppoolUniverseRn.setDescription("Cisco Firepower ippool:Universe:rn managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-IPPOOL-MIB",
    **{"cfprIppoolObjects": cfprIppoolObjects,
       "cfprIppoolAddrTable": cfprIppoolAddrTable,
       "cfprIppoolAddrEntry": cfprIppoolAddrEntry,
       "cfprIppoolAddrInstanceId": cfprIppoolAddrInstanceId,
       "cfprIppoolAddrDn": cfprIppoolAddrDn,
       "cfprIppoolAddrRn": cfprIppoolAddrRn,
       "cfprIppoolAddrAssigned": cfprIppoolAddrAssigned,
       "cfprIppoolAddrAssignedToDn": cfprIppoolAddrAssignedToDn,
       "cfprIppoolAddrGlobalAssignedCnt": cfprIppoolAddrGlobalAssignedCnt,
       "cfprIppoolAddrGlobalDefinedCnt": cfprIppoolAddrGlobalDefinedCnt,
       "cfprIppoolAddrId": cfprIppoolAddrId,
       "cfprIppoolAddrOwner": cfprIppoolAddrOwner,
       "cfprIppoolBlockTable": cfprIppoolBlockTable,
       "cfprIppoolBlockEntry": cfprIppoolBlockEntry,
       "cfprIppoolBlockInstanceId": cfprIppoolBlockInstanceId,
       "cfprIppoolBlockDn": cfprIppoolBlockDn,
       "cfprIppoolBlockRn": cfprIppoolBlockRn,
       "cfprIppoolBlockDefGw": cfprIppoolBlockDefGw,
       "cfprIppoolBlockFrom": cfprIppoolBlockFrom,
       "cfprIppoolBlockPrimDns": cfprIppoolBlockPrimDns,
       "cfprIppoolBlockSecDns": cfprIppoolBlockSecDns,
       "cfprIppoolBlockSubnet": cfprIppoolBlockSubnet,
       "cfprIppoolBlockTo": cfprIppoolBlockTo,
       "cfprIppoolIpV6AddrTable": cfprIppoolIpV6AddrTable,
       "cfprIppoolIpV6AddrEntry": cfprIppoolIpV6AddrEntry,
       "cfprIppoolIpV6AddrInstanceId": cfprIppoolIpV6AddrInstanceId,
       "cfprIppoolIpV6AddrDn": cfprIppoolIpV6AddrDn,
       "cfprIppoolIpV6AddrRn": cfprIppoolIpV6AddrRn,
       "cfprIppoolIpV6AddrAssigned": cfprIppoolIpV6AddrAssigned,
       "cfprIppoolIpV6AddrAssignedToDn": cfprIppoolIpV6AddrAssignedToDn,
       "cfprIppoolIpV6AddrGlobalAssignedCnt": cfprIppoolIpV6AddrGlobalAssignedCnt,
       "cfprIppoolIpV6AddrGlobalDefinedCnt": cfprIppoolIpV6AddrGlobalDefinedCnt,
       "cfprIppoolIpV6AddrId": cfprIppoolIpV6AddrId,
       "cfprIppoolIpV6AddrOwner": cfprIppoolIpV6AddrOwner,
       "cfprIppoolIpV6BlockTable": cfprIppoolIpV6BlockTable,
       "cfprIppoolIpV6BlockEntry": cfprIppoolIpV6BlockEntry,
       "cfprIppoolIpV6BlockInstanceId": cfprIppoolIpV6BlockInstanceId,
       "cfprIppoolIpV6BlockDn": cfprIppoolIpV6BlockDn,
       "cfprIppoolIpV6BlockRn": cfprIppoolIpV6BlockRn,
       "cfprIppoolIpV6BlockDefGw": cfprIppoolIpV6BlockDefGw,
       "cfprIppoolIpV6BlockFrom": cfprIppoolIpV6BlockFrom,
       "cfprIppoolIpV6BlockPrefix": cfprIppoolIpV6BlockPrefix,
       "cfprIppoolIpV6BlockPrimDns": cfprIppoolIpV6BlockPrimDns,
       "cfprIppoolIpV6BlockSecDns": cfprIppoolIpV6BlockSecDns,
       "cfprIppoolIpV6BlockTo": cfprIppoolIpV6BlockTo,
       "cfprIppoolIpV6PooledTable": cfprIppoolIpV6PooledTable,
       "cfprIppoolIpV6PooledEntry": cfprIppoolIpV6PooledEntry,
       "cfprIppoolIpV6PooledInstanceId": cfprIppoolIpV6PooledInstanceId,
       "cfprIppoolIpV6PooledDn": cfprIppoolIpV6PooledDn,
       "cfprIppoolIpV6PooledRn": cfprIppoolIpV6PooledRn,
       "cfprIppoolIpV6PooledAssigned": cfprIppoolIpV6PooledAssigned,
       "cfprIppoolIpV6PooledAssignedToDn": cfprIppoolIpV6PooledAssignedToDn,
       "cfprIppoolIpV6PooledDefGw": cfprIppoolIpV6PooledDefGw,
       "cfprIppoolIpV6PooledId": cfprIppoolIpV6PooledId,
       "cfprIppoolIpV6PooledPoolableDn": cfprIppoolIpV6PooledPoolableDn,
       "cfprIppoolIpV6PooledPrefix": cfprIppoolIpV6PooledPrefix,
       "cfprIppoolIpV6PooledPrevAssignedToDn": cfprIppoolIpV6PooledPrevAssignedToDn,
       "cfprIppoolIpV6PooledPrimDns": cfprIppoolIpV6PooledPrimDns,
       "cfprIppoolIpV6PooledSecDns": cfprIppoolIpV6PooledSecDns,
       "cfprIppoolPoolTable": cfprIppoolPoolTable,
       "cfprIppoolPoolEntry": cfprIppoolPoolEntry,
       "cfprIppoolPoolInstanceId": cfprIppoolPoolInstanceId,
       "cfprIppoolPoolDn": cfprIppoolPoolDn,
       "cfprIppoolPoolRn": cfprIppoolPoolRn,
       "cfprIppoolPoolAssigned": cfprIppoolPoolAssigned,
       "cfprIppoolPoolAssignmentOrder": cfprIppoolPoolAssignmentOrder,
       "cfprIppoolPoolDescr": cfprIppoolPoolDescr,
       "cfprIppoolPoolExtManaged": cfprIppoolPoolExtManaged,
       "cfprIppoolPoolGuid": cfprIppoolPoolGuid,
       "cfprIppoolPoolIntId": cfprIppoolPoolIntId,
       "cfprIppoolPoolIsNetBIOSEnabled": cfprIppoolPoolIsNetBIOSEnabled,
       "cfprIppoolPoolName": cfprIppoolPoolName,
       "cfprIppoolPoolPolicyLevel": cfprIppoolPoolPolicyLevel,
       "cfprIppoolPoolPolicyOwner": cfprIppoolPoolPolicyOwner,
       "cfprIppoolPoolSize": cfprIppoolPoolSize,
       "cfprIppoolPoolSupportsDHCP": cfprIppoolPoolSupportsDHCP,
       "cfprIppoolPoolV4Assigned": cfprIppoolPoolV4Assigned,
       "cfprIppoolPoolV4Size": cfprIppoolPoolV4Size,
       "cfprIppoolPoolV6Assigned": cfprIppoolPoolV6Assigned,
       "cfprIppoolPoolV6Size": cfprIppoolPoolV6Size,
       "cfprIppoolPoolableTable": cfprIppoolPoolableTable,
       "cfprIppoolPoolableEntry": cfprIppoolPoolableEntry,
       "cfprIppoolPoolableInstanceId": cfprIppoolPoolableInstanceId,
       "cfprIppoolPoolableDn": cfprIppoolPoolableDn,
       "cfprIppoolPoolableRn": cfprIppoolPoolableRn,
       "cfprIppoolPoolableId": cfprIppoolPoolableId,
       "cfprIppoolPoolablePoolDn": cfprIppoolPoolablePoolDn,
       "cfprIppoolPooledTable": cfprIppoolPooledTable,
       "cfprIppoolPooledEntry": cfprIppoolPooledEntry,
       "cfprIppoolPooledInstanceId": cfprIppoolPooledInstanceId,
       "cfprIppoolPooledDn": cfprIppoolPooledDn,
       "cfprIppoolPooledRn": cfprIppoolPooledRn,
       "cfprIppoolPooledAssigned": cfprIppoolPooledAssigned,
       "cfprIppoolPooledAssignedToDn": cfprIppoolPooledAssignedToDn,
       "cfprIppoolPooledDefGw": cfprIppoolPooledDefGw,
       "cfprIppoolPooledId": cfprIppoolPooledId,
       "cfprIppoolPooledPoolableDn": cfprIppoolPooledPoolableDn,
       "cfprIppoolPooledPrevAssignedToDn": cfprIppoolPooledPrevAssignedToDn,
       "cfprIppoolPooledPrimDns": cfprIppoolPooledPrimDns,
       "cfprIppoolPooledSecDns": cfprIppoolPooledSecDns,
       "cfprIppoolPooledSubnet": cfprIppoolPooledSubnet,
       "cfprIppoolUniverseTable": cfprIppoolUniverseTable,
       "cfprIppoolUniverseEntry": cfprIppoolUniverseEntry,
       "cfprIppoolUniverseInstanceId": cfprIppoolUniverseInstanceId,
       "cfprIppoolUniverseDn": cfprIppoolUniverseDn,
       "cfprIppoolUniverseRn": cfprIppoolUniverseRn}
)
