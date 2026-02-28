# SNMP MIB module (CISCO-FIREPOWER-AP-IPPOOL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-IPPOOL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:20:59 2026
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

(CfprApIppoolDHCPMode,
 CfprApIppoolManagementMode,
 CfprApIppoolNetBIOSMode,
 CfprApIppoolPoolAssignmentOrder,
 CfprApPolicyPolicyOwner,
 CfprApPoolElementOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApIppoolDHCPMode",
    "CfprApIppoolManagementMode",
    "CfprApIppoolNetBIOSMode",
    "CfprApIppoolPoolAssignmentOrder",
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

cfprApIppoolObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41)
)
if mibBuilder.loadTexts:
    cfprApIppoolObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApIppoolObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApIppoolObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApIppoolObjects.setDescription("MIB representation of the Cisco Firepower IPPOOL management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApIppoolAddrTable_Object = MibTable
cfprApIppoolAddrTable = _CfprApIppoolAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1)
)
if mibBuilder.loadTexts:
    cfprApIppoolAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrTable.setDescription("Cisco Firepower ippool:Addr managed object table")
_CfprApIppoolAddrEntry_Object = MibTableRow
cfprApIppoolAddrEntry = _CfprApIppoolAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1, 1)
)
cfprApIppoolAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IPPOOL-MIB", "cfprApIppoolAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIppoolAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrEntry.setDescription("Entry for the cfprApIppoolAddrTable table.")
_CfprApIppoolAddrInstanceId_Type = CfprApManagedObjectId
_CfprApIppoolAddrInstanceId_Object = MibTableColumn
cfprApIppoolAddrInstanceId = _CfprApIppoolAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1, 1, 1),
    _CfprApIppoolAddrInstanceId_Type()
)
cfprApIppoolAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIppoolAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIppoolAddrDn_Type = CfprApManagedObjectDn
_CfprApIppoolAddrDn_Object = MibTableColumn
cfprApIppoolAddrDn = _CfprApIppoolAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1, 1, 2),
    _CfprApIppoolAddrDn_Type()
)
cfprApIppoolAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrDn.setDescription("Cisco Firepower ippool:Addr:dn managed object property")
_CfprApIppoolAddrRn_Type = SnmpAdminString
_CfprApIppoolAddrRn_Object = MibTableColumn
cfprApIppoolAddrRn = _CfprApIppoolAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1, 1, 3),
    _CfprApIppoolAddrRn_Type()
)
cfprApIppoolAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrRn.setDescription("Cisco Firepower ippool:Addr:rn managed object property")
_CfprApIppoolAddrAssigned_Type = TruthValue
_CfprApIppoolAddrAssigned_Object = MibTableColumn
cfprApIppoolAddrAssigned = _CfprApIppoolAddrAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1, 1, 4),
    _CfprApIppoolAddrAssigned_Type()
)
cfprApIppoolAddrAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolAddrAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrAssigned.setDescription("Cisco Firepower ippool:Addr:assigned managed object property")
_CfprApIppoolAddrAssignedToDn_Type = SnmpAdminString
_CfprApIppoolAddrAssignedToDn_Object = MibTableColumn
cfprApIppoolAddrAssignedToDn = _CfprApIppoolAddrAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1, 1, 5),
    _CfprApIppoolAddrAssignedToDn_Type()
)
cfprApIppoolAddrAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolAddrAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrAssignedToDn.setDescription("Cisco Firepower ippool:Addr:assignedToDn managed object property")
_CfprApIppoolAddrGlobalAssignedCnt_Type = Gauge32
_CfprApIppoolAddrGlobalAssignedCnt_Object = MibTableColumn
cfprApIppoolAddrGlobalAssignedCnt = _CfprApIppoolAddrGlobalAssignedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1, 1, 6),
    _CfprApIppoolAddrGlobalAssignedCnt_Type()
)
cfprApIppoolAddrGlobalAssignedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolAddrGlobalAssignedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrGlobalAssignedCnt.setDescription("Cisco Firepower ippool:Addr:globalAssignedCnt managed object property")
_CfprApIppoolAddrGlobalDefinedCnt_Type = Gauge32
_CfprApIppoolAddrGlobalDefinedCnt_Object = MibTableColumn
cfprApIppoolAddrGlobalDefinedCnt = _CfprApIppoolAddrGlobalDefinedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1, 1, 7),
    _CfprApIppoolAddrGlobalDefinedCnt_Type()
)
cfprApIppoolAddrGlobalDefinedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolAddrGlobalDefinedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrGlobalDefinedCnt.setDescription("Cisco Firepower ippool:Addr:globalDefinedCnt managed object property")
_CfprApIppoolAddrId_Type = InetAddressIPv4
_CfprApIppoolAddrId_Object = MibTableColumn
cfprApIppoolAddrId = _CfprApIppoolAddrId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1, 1, 8),
    _CfprApIppoolAddrId_Type()
)
cfprApIppoolAddrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolAddrId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrId.setDescription("Cisco Firepower ippool:Addr:id managed object property")
_CfprApIppoolAddrOwner_Type = CfprApPoolElementOwner
_CfprApIppoolAddrOwner_Object = MibTableColumn
cfprApIppoolAddrOwner = _CfprApIppoolAddrOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 1, 1, 9),
    _CfprApIppoolAddrOwner_Type()
)
cfprApIppoolAddrOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolAddrOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolAddrOwner.setDescription("Cisco Firepower ippool:Addr:owner managed object property")
_CfprApIppoolBlockTable_Object = MibTable
cfprApIppoolBlockTable = _CfprApIppoolBlockTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2)
)
if mibBuilder.loadTexts:
    cfprApIppoolBlockTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockTable.setDescription("Cisco Firepower ippool:Block managed object table")
_CfprApIppoolBlockEntry_Object = MibTableRow
cfprApIppoolBlockEntry = _CfprApIppoolBlockEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2, 1)
)
cfprApIppoolBlockEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IPPOOL-MIB", "cfprApIppoolBlockInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIppoolBlockEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockEntry.setDescription("Entry for the cfprApIppoolBlockTable table.")
_CfprApIppoolBlockInstanceId_Type = CfprApManagedObjectId
_CfprApIppoolBlockInstanceId_Object = MibTableColumn
cfprApIppoolBlockInstanceId = _CfprApIppoolBlockInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2, 1, 1),
    _CfprApIppoolBlockInstanceId_Type()
)
cfprApIppoolBlockInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIppoolBlockInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIppoolBlockDn_Type = CfprApManagedObjectDn
_CfprApIppoolBlockDn_Object = MibTableColumn
cfprApIppoolBlockDn = _CfprApIppoolBlockDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2, 1, 2),
    _CfprApIppoolBlockDn_Type()
)
cfprApIppoolBlockDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolBlockDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockDn.setDescription("Cisco Firepower ippool:Block:dn managed object property")
_CfprApIppoolBlockRn_Type = SnmpAdminString
_CfprApIppoolBlockRn_Object = MibTableColumn
cfprApIppoolBlockRn = _CfprApIppoolBlockRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2, 1, 3),
    _CfprApIppoolBlockRn_Type()
)
cfprApIppoolBlockRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolBlockRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockRn.setDescription("Cisco Firepower ippool:Block:rn managed object property")
_CfprApIppoolBlockDefGw_Type = InetAddressIPv4
_CfprApIppoolBlockDefGw_Object = MibTableColumn
cfprApIppoolBlockDefGw = _CfprApIppoolBlockDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2, 1, 4),
    _CfprApIppoolBlockDefGw_Type()
)
cfprApIppoolBlockDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolBlockDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockDefGw.setDescription("Cisco Firepower ippool:Block:defGw managed object property")
_CfprApIppoolBlockFrom_Type = InetAddressIPv4
_CfprApIppoolBlockFrom_Object = MibTableColumn
cfprApIppoolBlockFrom = _CfprApIppoolBlockFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2, 1, 5),
    _CfprApIppoolBlockFrom_Type()
)
cfprApIppoolBlockFrom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolBlockFrom.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockFrom.setDescription("Cisco Firepower ippool:Block:from managed object property")
_CfprApIppoolBlockPrimDns_Type = InetAddressIPv4
_CfprApIppoolBlockPrimDns_Object = MibTableColumn
cfprApIppoolBlockPrimDns = _CfprApIppoolBlockPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2, 1, 6),
    _CfprApIppoolBlockPrimDns_Type()
)
cfprApIppoolBlockPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolBlockPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockPrimDns.setDescription("Cisco Firepower ippool:Block:primDns managed object property")
_CfprApIppoolBlockSecDns_Type = InetAddressIPv4
_CfprApIppoolBlockSecDns_Object = MibTableColumn
cfprApIppoolBlockSecDns = _CfprApIppoolBlockSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2, 1, 7),
    _CfprApIppoolBlockSecDns_Type()
)
cfprApIppoolBlockSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolBlockSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockSecDns.setDescription("Cisco Firepower ippool:Block:secDns managed object property")
_CfprApIppoolBlockSubnet_Type = InetAddressIPv4
_CfprApIppoolBlockSubnet_Object = MibTableColumn
cfprApIppoolBlockSubnet = _CfprApIppoolBlockSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2, 1, 8),
    _CfprApIppoolBlockSubnet_Type()
)
cfprApIppoolBlockSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolBlockSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockSubnet.setDescription("Cisco Firepower ippool:Block:subnet managed object property")
_CfprApIppoolBlockTo_Type = InetAddressIPv4
_CfprApIppoolBlockTo_Object = MibTableColumn
cfprApIppoolBlockTo = _CfprApIppoolBlockTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 2, 1, 9),
    _CfprApIppoolBlockTo_Type()
)
cfprApIppoolBlockTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolBlockTo.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolBlockTo.setDescription("Cisco Firepower ippool:Block:to managed object property")
_CfprApIppoolIpV6AddrTable_Object = MibTable
cfprApIppoolIpV6AddrTable = _CfprApIppoolIpV6AddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3)
)
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrTable.setDescription("Cisco Firepower ippool:IpV6Addr managed object table")
_CfprApIppoolIpV6AddrEntry_Object = MibTableRow
cfprApIppoolIpV6AddrEntry = _CfprApIppoolIpV6AddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3, 1)
)
cfprApIppoolIpV6AddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IPPOOL-MIB", "cfprApIppoolIpV6AddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrEntry.setDescription("Entry for the cfprApIppoolIpV6AddrTable table.")
_CfprApIppoolIpV6AddrInstanceId_Type = CfprApManagedObjectId
_CfprApIppoolIpV6AddrInstanceId_Object = MibTableColumn
cfprApIppoolIpV6AddrInstanceId = _CfprApIppoolIpV6AddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3, 1, 1),
    _CfprApIppoolIpV6AddrInstanceId_Type()
)
cfprApIppoolIpV6AddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIppoolIpV6AddrDn_Type = CfprApManagedObjectDn
_CfprApIppoolIpV6AddrDn_Object = MibTableColumn
cfprApIppoolIpV6AddrDn = _CfprApIppoolIpV6AddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3, 1, 2),
    _CfprApIppoolIpV6AddrDn_Type()
)
cfprApIppoolIpV6AddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrDn.setDescription("Cisco Firepower ippool:IpV6Addr:dn managed object property")
_CfprApIppoolIpV6AddrRn_Type = SnmpAdminString
_CfprApIppoolIpV6AddrRn_Object = MibTableColumn
cfprApIppoolIpV6AddrRn = _CfprApIppoolIpV6AddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3, 1, 3),
    _CfprApIppoolIpV6AddrRn_Type()
)
cfprApIppoolIpV6AddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrRn.setDescription("Cisco Firepower ippool:IpV6Addr:rn managed object property")
_CfprApIppoolIpV6AddrAssigned_Type = TruthValue
_CfprApIppoolIpV6AddrAssigned_Object = MibTableColumn
cfprApIppoolIpV6AddrAssigned = _CfprApIppoolIpV6AddrAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3, 1, 4),
    _CfprApIppoolIpV6AddrAssigned_Type()
)
cfprApIppoolIpV6AddrAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrAssigned.setDescription("Cisco Firepower ippool:IpV6Addr:assigned managed object property")
_CfprApIppoolIpV6AddrAssignedToDn_Type = SnmpAdminString
_CfprApIppoolIpV6AddrAssignedToDn_Object = MibTableColumn
cfprApIppoolIpV6AddrAssignedToDn = _CfprApIppoolIpV6AddrAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3, 1, 5),
    _CfprApIppoolIpV6AddrAssignedToDn_Type()
)
cfprApIppoolIpV6AddrAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrAssignedToDn.setDescription("Cisco Firepower ippool:IpV6Addr:assignedToDn managed object property")
_CfprApIppoolIpV6AddrGlobalAssignedCnt_Type = Gauge32
_CfprApIppoolIpV6AddrGlobalAssignedCnt_Object = MibTableColumn
cfprApIppoolIpV6AddrGlobalAssignedCnt = _CfprApIppoolIpV6AddrGlobalAssignedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3, 1, 6),
    _CfprApIppoolIpV6AddrGlobalAssignedCnt_Type()
)
cfprApIppoolIpV6AddrGlobalAssignedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrGlobalAssignedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrGlobalAssignedCnt.setDescription("Cisco Firepower ippool:IpV6Addr:globalAssignedCnt managed object property")
_CfprApIppoolIpV6AddrGlobalDefinedCnt_Type = Gauge32
_CfprApIppoolIpV6AddrGlobalDefinedCnt_Object = MibTableColumn
cfprApIppoolIpV6AddrGlobalDefinedCnt = _CfprApIppoolIpV6AddrGlobalDefinedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3, 1, 7),
    _CfprApIppoolIpV6AddrGlobalDefinedCnt_Type()
)
cfprApIppoolIpV6AddrGlobalDefinedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrGlobalDefinedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrGlobalDefinedCnt.setDescription("Cisco Firepower ippool:IpV6Addr:globalDefinedCnt managed object property")
_CfprApIppoolIpV6AddrId_Type = InetAddressIPv6
_CfprApIppoolIpV6AddrId_Object = MibTableColumn
cfprApIppoolIpV6AddrId = _CfprApIppoolIpV6AddrId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3, 1, 8),
    _CfprApIppoolIpV6AddrId_Type()
)
cfprApIppoolIpV6AddrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrId.setDescription("Cisco Firepower ippool:IpV6Addr:id managed object property")
_CfprApIppoolIpV6AddrOwner_Type = CfprApPoolElementOwner
_CfprApIppoolIpV6AddrOwner_Object = MibTableColumn
cfprApIppoolIpV6AddrOwner = _CfprApIppoolIpV6AddrOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 3, 1, 9),
    _CfprApIppoolIpV6AddrOwner_Type()
)
cfprApIppoolIpV6AddrOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6AddrOwner.setDescription("Cisco Firepower ippool:IpV6Addr:owner managed object property")
_CfprApIppoolIpV6BlockTable_Object = MibTable
cfprApIppoolIpV6BlockTable = _CfprApIppoolIpV6BlockTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4)
)
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockTable.setDescription("Cisco Firepower ippool:IpV6Block managed object table")
_CfprApIppoolIpV6BlockEntry_Object = MibTableRow
cfprApIppoolIpV6BlockEntry = _CfprApIppoolIpV6BlockEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4, 1)
)
cfprApIppoolIpV6BlockEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IPPOOL-MIB", "cfprApIppoolIpV6BlockInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockEntry.setDescription("Entry for the cfprApIppoolIpV6BlockTable table.")
_CfprApIppoolIpV6BlockInstanceId_Type = CfprApManagedObjectId
_CfprApIppoolIpV6BlockInstanceId_Object = MibTableColumn
cfprApIppoolIpV6BlockInstanceId = _CfprApIppoolIpV6BlockInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4, 1, 1),
    _CfprApIppoolIpV6BlockInstanceId_Type()
)
cfprApIppoolIpV6BlockInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIppoolIpV6BlockDn_Type = CfprApManagedObjectDn
_CfprApIppoolIpV6BlockDn_Object = MibTableColumn
cfprApIppoolIpV6BlockDn = _CfprApIppoolIpV6BlockDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4, 1, 2),
    _CfprApIppoolIpV6BlockDn_Type()
)
cfprApIppoolIpV6BlockDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockDn.setDescription("Cisco Firepower ippool:IpV6Block:dn managed object property")
_CfprApIppoolIpV6BlockRn_Type = SnmpAdminString
_CfprApIppoolIpV6BlockRn_Object = MibTableColumn
cfprApIppoolIpV6BlockRn = _CfprApIppoolIpV6BlockRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4, 1, 3),
    _CfprApIppoolIpV6BlockRn_Type()
)
cfprApIppoolIpV6BlockRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockRn.setDescription("Cisco Firepower ippool:IpV6Block:rn managed object property")
_CfprApIppoolIpV6BlockDefGw_Type = InetAddressIPv6
_CfprApIppoolIpV6BlockDefGw_Object = MibTableColumn
cfprApIppoolIpV6BlockDefGw = _CfprApIppoolIpV6BlockDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4, 1, 4),
    _CfprApIppoolIpV6BlockDefGw_Type()
)
cfprApIppoolIpV6BlockDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockDefGw.setDescription("Cisco Firepower ippool:IpV6Block:defGw managed object property")
_CfprApIppoolIpV6BlockFrom_Type = InetAddressIPv6
_CfprApIppoolIpV6BlockFrom_Object = MibTableColumn
cfprApIppoolIpV6BlockFrom = _CfprApIppoolIpV6BlockFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4, 1, 5),
    _CfprApIppoolIpV6BlockFrom_Type()
)
cfprApIppoolIpV6BlockFrom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockFrom.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockFrom.setDescription("Cisco Firepower ippool:IpV6Block:from managed object property")
_CfprApIppoolIpV6BlockPrefix_Type = Gauge32
_CfprApIppoolIpV6BlockPrefix_Object = MibTableColumn
cfprApIppoolIpV6BlockPrefix = _CfprApIppoolIpV6BlockPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4, 1, 6),
    _CfprApIppoolIpV6BlockPrefix_Type()
)
cfprApIppoolIpV6BlockPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockPrefix.setDescription("Cisco Firepower ippool:IpV6Block:prefix managed object property")
_CfprApIppoolIpV6BlockPrimDns_Type = InetAddressIPv6
_CfprApIppoolIpV6BlockPrimDns_Object = MibTableColumn
cfprApIppoolIpV6BlockPrimDns = _CfprApIppoolIpV6BlockPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4, 1, 7),
    _CfprApIppoolIpV6BlockPrimDns_Type()
)
cfprApIppoolIpV6BlockPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockPrimDns.setDescription("Cisco Firepower ippool:IpV6Block:primDns managed object property")
_CfprApIppoolIpV6BlockSecDns_Type = InetAddressIPv6
_CfprApIppoolIpV6BlockSecDns_Object = MibTableColumn
cfprApIppoolIpV6BlockSecDns = _CfprApIppoolIpV6BlockSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4, 1, 8),
    _CfprApIppoolIpV6BlockSecDns_Type()
)
cfprApIppoolIpV6BlockSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockSecDns.setDescription("Cisco Firepower ippool:IpV6Block:secDns managed object property")
_CfprApIppoolIpV6BlockTo_Type = InetAddressIPv6
_CfprApIppoolIpV6BlockTo_Object = MibTableColumn
cfprApIppoolIpV6BlockTo = _CfprApIppoolIpV6BlockTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 4, 1, 9),
    _CfprApIppoolIpV6BlockTo_Type()
)
cfprApIppoolIpV6BlockTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockTo.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6BlockTo.setDescription("Cisco Firepower ippool:IpV6Block:to managed object property")
_CfprApIppoolIpV6PooledTable_Object = MibTable
cfprApIppoolIpV6PooledTable = _CfprApIppoolIpV6PooledTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5)
)
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledTable.setDescription("Cisco Firepower ippool:IpV6Pooled managed object table")
_CfprApIppoolIpV6PooledEntry_Object = MibTableRow
cfprApIppoolIpV6PooledEntry = _CfprApIppoolIpV6PooledEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1)
)
cfprApIppoolIpV6PooledEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IPPOOL-MIB", "cfprApIppoolIpV6PooledInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledEntry.setDescription("Entry for the cfprApIppoolIpV6PooledTable table.")
_CfprApIppoolIpV6PooledInstanceId_Type = CfprApManagedObjectId
_CfprApIppoolIpV6PooledInstanceId_Object = MibTableColumn
cfprApIppoolIpV6PooledInstanceId = _CfprApIppoolIpV6PooledInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 1),
    _CfprApIppoolIpV6PooledInstanceId_Type()
)
cfprApIppoolIpV6PooledInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIppoolIpV6PooledDn_Type = CfprApManagedObjectDn
_CfprApIppoolIpV6PooledDn_Object = MibTableColumn
cfprApIppoolIpV6PooledDn = _CfprApIppoolIpV6PooledDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 2),
    _CfprApIppoolIpV6PooledDn_Type()
)
cfprApIppoolIpV6PooledDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledDn.setDescription("Cisco Firepower ippool:IpV6Pooled:dn managed object property")
_CfprApIppoolIpV6PooledRn_Type = SnmpAdminString
_CfprApIppoolIpV6PooledRn_Object = MibTableColumn
cfprApIppoolIpV6PooledRn = _CfprApIppoolIpV6PooledRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 3),
    _CfprApIppoolIpV6PooledRn_Type()
)
cfprApIppoolIpV6PooledRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledRn.setDescription("Cisco Firepower ippool:IpV6Pooled:rn managed object property")
_CfprApIppoolIpV6PooledAssigned_Type = TruthValue
_CfprApIppoolIpV6PooledAssigned_Object = MibTableColumn
cfprApIppoolIpV6PooledAssigned = _CfprApIppoolIpV6PooledAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 4),
    _CfprApIppoolIpV6PooledAssigned_Type()
)
cfprApIppoolIpV6PooledAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledAssigned.setDescription("Cisco Firepower ippool:IpV6Pooled:assigned managed object property")
_CfprApIppoolIpV6PooledAssignedToDn_Type = SnmpAdminString
_CfprApIppoolIpV6PooledAssignedToDn_Object = MibTableColumn
cfprApIppoolIpV6PooledAssignedToDn = _CfprApIppoolIpV6PooledAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 5),
    _CfprApIppoolIpV6PooledAssignedToDn_Type()
)
cfprApIppoolIpV6PooledAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledAssignedToDn.setDescription("Cisco Firepower ippool:IpV6Pooled:assignedToDn managed object property")
_CfprApIppoolIpV6PooledDefGw_Type = InetAddressIPv6
_CfprApIppoolIpV6PooledDefGw_Object = MibTableColumn
cfprApIppoolIpV6PooledDefGw = _CfprApIppoolIpV6PooledDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 6),
    _CfprApIppoolIpV6PooledDefGw_Type()
)
cfprApIppoolIpV6PooledDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledDefGw.setDescription("Cisco Firepower ippool:IpV6Pooled:defGw managed object property")
_CfprApIppoolIpV6PooledId_Type = InetAddressIPv6
_CfprApIppoolIpV6PooledId_Object = MibTableColumn
cfprApIppoolIpV6PooledId = _CfprApIppoolIpV6PooledId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 7),
    _CfprApIppoolIpV6PooledId_Type()
)
cfprApIppoolIpV6PooledId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledId.setDescription("Cisco Firepower ippool:IpV6Pooled:id managed object property")
_CfprApIppoolIpV6PooledPoolableDn_Type = SnmpAdminString
_CfprApIppoolIpV6PooledPoolableDn_Object = MibTableColumn
cfprApIppoolIpV6PooledPoolableDn = _CfprApIppoolIpV6PooledPoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 8),
    _CfprApIppoolIpV6PooledPoolableDn_Type()
)
cfprApIppoolIpV6PooledPoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledPoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledPoolableDn.setDescription("Cisco Firepower ippool:IpV6Pooled:poolableDn managed object property")
_CfprApIppoolIpV6PooledPrefix_Type = Gauge32
_CfprApIppoolIpV6PooledPrefix_Object = MibTableColumn
cfprApIppoolIpV6PooledPrefix = _CfprApIppoolIpV6PooledPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 9),
    _CfprApIppoolIpV6PooledPrefix_Type()
)
cfprApIppoolIpV6PooledPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledPrefix.setDescription("Cisco Firepower ippool:IpV6Pooled:prefix managed object property")
_CfprApIppoolIpV6PooledPrevAssignedToDn_Type = SnmpAdminString
_CfprApIppoolIpV6PooledPrevAssignedToDn_Object = MibTableColumn
cfprApIppoolIpV6PooledPrevAssignedToDn = _CfprApIppoolIpV6PooledPrevAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 10),
    _CfprApIppoolIpV6PooledPrevAssignedToDn_Type()
)
cfprApIppoolIpV6PooledPrevAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledPrevAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledPrevAssignedToDn.setDescription("Cisco Firepower ippool:IpV6Pooled:prevAssignedToDn managed object property")
_CfprApIppoolIpV6PooledPrimDns_Type = InetAddressIPv6
_CfprApIppoolIpV6PooledPrimDns_Object = MibTableColumn
cfprApIppoolIpV6PooledPrimDns = _CfprApIppoolIpV6PooledPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 11),
    _CfprApIppoolIpV6PooledPrimDns_Type()
)
cfprApIppoolIpV6PooledPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledPrimDns.setDescription("Cisco Firepower ippool:IpV6Pooled:primDns managed object property")
_CfprApIppoolIpV6PooledSecDns_Type = InetAddressIPv6
_CfprApIppoolIpV6PooledSecDns_Object = MibTableColumn
cfprApIppoolIpV6PooledSecDns = _CfprApIppoolIpV6PooledSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 5, 1, 12),
    _CfprApIppoolIpV6PooledSecDns_Type()
)
cfprApIppoolIpV6PooledSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolIpV6PooledSecDns.setDescription("Cisco Firepower ippool:IpV6Pooled:secDns managed object property")
_CfprApIppoolPoolTable_Object = MibTable
cfprApIppoolPoolTable = _CfprApIppoolPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6)
)
if mibBuilder.loadTexts:
    cfprApIppoolPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolTable.setDescription("Cisco Firepower ippool:Pool managed object table")
_CfprApIppoolPoolEntry_Object = MibTableRow
cfprApIppoolPoolEntry = _CfprApIppoolPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1)
)
cfprApIppoolPoolEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IPPOOL-MIB", "cfprApIppoolPoolInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIppoolPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolEntry.setDescription("Entry for the cfprApIppoolPoolTable table.")
_CfprApIppoolPoolInstanceId_Type = CfprApManagedObjectId
_CfprApIppoolPoolInstanceId_Object = MibTableColumn
cfprApIppoolPoolInstanceId = _CfprApIppoolPoolInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 1),
    _CfprApIppoolPoolInstanceId_Type()
)
cfprApIppoolPoolInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIppoolPoolInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIppoolPoolDn_Type = CfprApManagedObjectDn
_CfprApIppoolPoolDn_Object = MibTableColumn
cfprApIppoolPoolDn = _CfprApIppoolPoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 2),
    _CfprApIppoolPoolDn_Type()
)
cfprApIppoolPoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolDn.setDescription("Cisco Firepower ippool:Pool:dn managed object property")
_CfprApIppoolPoolRn_Type = SnmpAdminString
_CfprApIppoolPoolRn_Object = MibTableColumn
cfprApIppoolPoolRn = _CfprApIppoolPoolRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 3),
    _CfprApIppoolPoolRn_Type()
)
cfprApIppoolPoolRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolRn.setDescription("Cisco Firepower ippool:Pool:rn managed object property")
_CfprApIppoolPoolAssigned_Type = Gauge32
_CfprApIppoolPoolAssigned_Object = MibTableColumn
cfprApIppoolPoolAssigned = _CfprApIppoolPoolAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 4),
    _CfprApIppoolPoolAssigned_Type()
)
cfprApIppoolPoolAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolAssigned.setDescription("Cisco Firepower ippool:Pool:assigned managed object property")
_CfprApIppoolPoolAssignmentOrder_Type = CfprApIppoolPoolAssignmentOrder
_CfprApIppoolPoolAssignmentOrder_Object = MibTableColumn
cfprApIppoolPoolAssignmentOrder = _CfprApIppoolPoolAssignmentOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 5),
    _CfprApIppoolPoolAssignmentOrder_Type()
)
cfprApIppoolPoolAssignmentOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolAssignmentOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolAssignmentOrder.setDescription("Cisco Firepower ippool:Pool:assignmentOrder managed object property")
_CfprApIppoolPoolDescr_Type = SnmpAdminString
_CfprApIppoolPoolDescr_Object = MibTableColumn
cfprApIppoolPoolDescr = _CfprApIppoolPoolDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 6),
    _CfprApIppoolPoolDescr_Type()
)
cfprApIppoolPoolDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolDescr.setDescription("Cisco Firepower ippool:Pool:descr managed object property")
_CfprApIppoolPoolExtManaged_Type = CfprApIppoolManagementMode
_CfprApIppoolPoolExtManaged_Object = MibTableColumn
cfprApIppoolPoolExtManaged = _CfprApIppoolPoolExtManaged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 7),
    _CfprApIppoolPoolExtManaged_Type()
)
cfprApIppoolPoolExtManaged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolExtManaged.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolExtManaged.setDescription("Cisco Firepower ippool:Pool:extManaged managed object property")
_CfprApIppoolPoolGuid_Type = SnmpAdminString
_CfprApIppoolPoolGuid_Object = MibTableColumn
cfprApIppoolPoolGuid = _CfprApIppoolPoolGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 8),
    _CfprApIppoolPoolGuid_Type()
)
cfprApIppoolPoolGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolGuid.setDescription("Cisco Firepower ippool:Pool:guid managed object property")
_CfprApIppoolPoolIntId_Type = SnmpAdminString
_CfprApIppoolPoolIntId_Object = MibTableColumn
cfprApIppoolPoolIntId = _CfprApIppoolPoolIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 9),
    _CfprApIppoolPoolIntId_Type()
)
cfprApIppoolPoolIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolIntId.setDescription("Cisco Firepower ippool:Pool:intId managed object property")
_CfprApIppoolPoolIsNetBIOSEnabled_Type = CfprApIppoolNetBIOSMode
_CfprApIppoolPoolIsNetBIOSEnabled_Object = MibTableColumn
cfprApIppoolPoolIsNetBIOSEnabled = _CfprApIppoolPoolIsNetBIOSEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 10),
    _CfprApIppoolPoolIsNetBIOSEnabled_Type()
)
cfprApIppoolPoolIsNetBIOSEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolIsNetBIOSEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolIsNetBIOSEnabled.setDescription("Cisco Firepower ippool:Pool:isNetBIOSEnabled managed object property")
_CfprApIppoolPoolName_Type = SnmpAdminString
_CfprApIppoolPoolName_Object = MibTableColumn
cfprApIppoolPoolName = _CfprApIppoolPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 11),
    _CfprApIppoolPoolName_Type()
)
cfprApIppoolPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolName.setDescription("Cisco Firepower ippool:Pool:name managed object property")
_CfprApIppoolPoolPolicyLevel_Type = Gauge32
_CfprApIppoolPoolPolicyLevel_Object = MibTableColumn
cfprApIppoolPoolPolicyLevel = _CfprApIppoolPoolPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 12),
    _CfprApIppoolPoolPolicyLevel_Type()
)
cfprApIppoolPoolPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolPolicyLevel.setDescription("Cisco Firepower ippool:Pool:policyLevel managed object property")
_CfprApIppoolPoolPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApIppoolPoolPolicyOwner_Object = MibTableColumn
cfprApIppoolPoolPolicyOwner = _CfprApIppoolPoolPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 13),
    _CfprApIppoolPoolPolicyOwner_Type()
)
cfprApIppoolPoolPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolPolicyOwner.setDescription("Cisco Firepower ippool:Pool:policyOwner managed object property")
_CfprApIppoolPoolSize_Type = Gauge32
_CfprApIppoolPoolSize_Object = MibTableColumn
cfprApIppoolPoolSize = _CfprApIppoolPoolSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 14),
    _CfprApIppoolPoolSize_Type()
)
cfprApIppoolPoolSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolSize.setDescription("Cisco Firepower ippool:Pool:size managed object property")
_CfprApIppoolPoolSupportsDHCP_Type = CfprApIppoolDHCPMode
_CfprApIppoolPoolSupportsDHCP_Object = MibTableColumn
cfprApIppoolPoolSupportsDHCP = _CfprApIppoolPoolSupportsDHCP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 15),
    _CfprApIppoolPoolSupportsDHCP_Type()
)
cfprApIppoolPoolSupportsDHCP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolSupportsDHCP.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolSupportsDHCP.setDescription("Cisco Firepower ippool:Pool:supportsDHCP managed object property")
_CfprApIppoolPoolV4Assigned_Type = Gauge32
_CfprApIppoolPoolV4Assigned_Object = MibTableColumn
cfprApIppoolPoolV4Assigned = _CfprApIppoolPoolV4Assigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 16),
    _CfprApIppoolPoolV4Assigned_Type()
)
cfprApIppoolPoolV4Assigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolV4Assigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolV4Assigned.setDescription("Cisco Firepower ippool:Pool:v4Assigned managed object property")
_CfprApIppoolPoolV4Size_Type = Gauge32
_CfprApIppoolPoolV4Size_Object = MibTableColumn
cfprApIppoolPoolV4Size = _CfprApIppoolPoolV4Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 17),
    _CfprApIppoolPoolV4Size_Type()
)
cfprApIppoolPoolV4Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolV4Size.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolV4Size.setDescription("Cisco Firepower ippool:Pool:v4Size managed object property")
_CfprApIppoolPoolV6Assigned_Type = Gauge32
_CfprApIppoolPoolV6Assigned_Object = MibTableColumn
cfprApIppoolPoolV6Assigned = _CfprApIppoolPoolV6Assigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 18),
    _CfprApIppoolPoolV6Assigned_Type()
)
cfprApIppoolPoolV6Assigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolV6Assigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolV6Assigned.setDescription("Cisco Firepower ippool:Pool:v6Assigned managed object property")
_CfprApIppoolPoolV6Size_Type = Gauge32
_CfprApIppoolPoolV6Size_Object = MibTableColumn
cfprApIppoolPoolV6Size = _CfprApIppoolPoolV6Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 6, 1, 19),
    _CfprApIppoolPoolV6Size_Type()
)
cfprApIppoolPoolV6Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolV6Size.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolV6Size.setDescription("Cisco Firepower ippool:Pool:v6Size managed object property")
_CfprApIppoolPoolableTable_Object = MibTable
cfprApIppoolPoolableTable = _CfprApIppoolPoolableTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 7)
)
if mibBuilder.loadTexts:
    cfprApIppoolPoolableTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolableTable.setDescription("Cisco Firepower ippool:Poolable managed object table")
_CfprApIppoolPoolableEntry_Object = MibTableRow
cfprApIppoolPoolableEntry = _CfprApIppoolPoolableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 7, 1)
)
cfprApIppoolPoolableEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IPPOOL-MIB", "cfprApIppoolPoolableInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIppoolPoolableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolableEntry.setDescription("Entry for the cfprApIppoolPoolableTable table.")
_CfprApIppoolPoolableInstanceId_Type = CfprApManagedObjectId
_CfprApIppoolPoolableInstanceId_Object = MibTableColumn
cfprApIppoolPoolableInstanceId = _CfprApIppoolPoolableInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 7, 1, 1),
    _CfprApIppoolPoolableInstanceId_Type()
)
cfprApIppoolPoolableInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIppoolPoolableInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolableInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIppoolPoolableDn_Type = CfprApManagedObjectDn
_CfprApIppoolPoolableDn_Object = MibTableColumn
cfprApIppoolPoolableDn = _CfprApIppoolPoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 7, 1, 2),
    _CfprApIppoolPoolableDn_Type()
)
cfprApIppoolPoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolableDn.setDescription("Cisco Firepower ippool:Poolable:dn managed object property")
_CfprApIppoolPoolableRn_Type = SnmpAdminString
_CfprApIppoolPoolableRn_Object = MibTableColumn
cfprApIppoolPoolableRn = _CfprApIppoolPoolableRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 7, 1, 3),
    _CfprApIppoolPoolableRn_Type()
)
cfprApIppoolPoolableRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolableRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolableRn.setDescription("Cisco Firepower ippool:Poolable:rn managed object property")
_CfprApIppoolPoolableId_Type = Unsigned64
_CfprApIppoolPoolableId_Object = MibTableColumn
cfprApIppoolPoolableId = _CfprApIppoolPoolableId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 7, 1, 4),
    _CfprApIppoolPoolableId_Type()
)
cfprApIppoolPoolableId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolableId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolableId.setDescription("Cisco Firepower ippool:Poolable:id managed object property")
_CfprApIppoolPoolablePoolDn_Type = SnmpAdminString
_CfprApIppoolPoolablePoolDn_Object = MibTableColumn
cfprApIppoolPoolablePoolDn = _CfprApIppoolPoolablePoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 7, 1, 5),
    _CfprApIppoolPoolablePoolDn_Type()
)
cfprApIppoolPoolablePoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPoolablePoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPoolablePoolDn.setDescription("Cisco Firepower ippool:Poolable:poolDn managed object property")
_CfprApIppoolPooledTable_Object = MibTable
cfprApIppoolPooledTable = _CfprApIppoolPooledTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8)
)
if mibBuilder.loadTexts:
    cfprApIppoolPooledTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledTable.setDescription("Cisco Firepower ippool:Pooled managed object table")
_CfprApIppoolPooledEntry_Object = MibTableRow
cfprApIppoolPooledEntry = _CfprApIppoolPooledEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1)
)
cfprApIppoolPooledEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IPPOOL-MIB", "cfprApIppoolPooledInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIppoolPooledEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledEntry.setDescription("Entry for the cfprApIppoolPooledTable table.")
_CfprApIppoolPooledInstanceId_Type = CfprApManagedObjectId
_CfprApIppoolPooledInstanceId_Object = MibTableColumn
cfprApIppoolPooledInstanceId = _CfprApIppoolPooledInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 1),
    _CfprApIppoolPooledInstanceId_Type()
)
cfprApIppoolPooledInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIppoolPooledInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIppoolPooledDn_Type = CfprApManagedObjectDn
_CfprApIppoolPooledDn_Object = MibTableColumn
cfprApIppoolPooledDn = _CfprApIppoolPooledDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 2),
    _CfprApIppoolPooledDn_Type()
)
cfprApIppoolPooledDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledDn.setDescription("Cisco Firepower ippool:Pooled:dn managed object property")
_CfprApIppoolPooledRn_Type = SnmpAdminString
_CfprApIppoolPooledRn_Object = MibTableColumn
cfprApIppoolPooledRn = _CfprApIppoolPooledRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 3),
    _CfprApIppoolPooledRn_Type()
)
cfprApIppoolPooledRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledRn.setDescription("Cisco Firepower ippool:Pooled:rn managed object property")
_CfprApIppoolPooledAssigned_Type = TruthValue
_CfprApIppoolPooledAssigned_Object = MibTableColumn
cfprApIppoolPooledAssigned = _CfprApIppoolPooledAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 4),
    _CfprApIppoolPooledAssigned_Type()
)
cfprApIppoolPooledAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledAssigned.setDescription("Cisco Firepower ippool:Pooled:assigned managed object property")
_CfprApIppoolPooledAssignedToDn_Type = SnmpAdminString
_CfprApIppoolPooledAssignedToDn_Object = MibTableColumn
cfprApIppoolPooledAssignedToDn = _CfprApIppoolPooledAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 5),
    _CfprApIppoolPooledAssignedToDn_Type()
)
cfprApIppoolPooledAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledAssignedToDn.setDescription("Cisco Firepower ippool:Pooled:assignedToDn managed object property")
_CfprApIppoolPooledDefGw_Type = InetAddressIPv4
_CfprApIppoolPooledDefGw_Object = MibTableColumn
cfprApIppoolPooledDefGw = _CfprApIppoolPooledDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 6),
    _CfprApIppoolPooledDefGw_Type()
)
cfprApIppoolPooledDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledDefGw.setDescription("Cisco Firepower ippool:Pooled:defGw managed object property")
_CfprApIppoolPooledId_Type = InetAddressIPv4
_CfprApIppoolPooledId_Object = MibTableColumn
cfprApIppoolPooledId = _CfprApIppoolPooledId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 7),
    _CfprApIppoolPooledId_Type()
)
cfprApIppoolPooledId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledId.setDescription("Cisco Firepower ippool:Pooled:id managed object property")
_CfprApIppoolPooledPoolableDn_Type = SnmpAdminString
_CfprApIppoolPooledPoolableDn_Object = MibTableColumn
cfprApIppoolPooledPoolableDn = _CfprApIppoolPooledPoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 8),
    _CfprApIppoolPooledPoolableDn_Type()
)
cfprApIppoolPooledPoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledPoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledPoolableDn.setDescription("Cisco Firepower ippool:Pooled:poolableDn managed object property")
_CfprApIppoolPooledPrevAssignedToDn_Type = SnmpAdminString
_CfprApIppoolPooledPrevAssignedToDn_Object = MibTableColumn
cfprApIppoolPooledPrevAssignedToDn = _CfprApIppoolPooledPrevAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 9),
    _CfprApIppoolPooledPrevAssignedToDn_Type()
)
cfprApIppoolPooledPrevAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledPrevAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledPrevAssignedToDn.setDescription("Cisco Firepower ippool:Pooled:prevAssignedToDn managed object property")
_CfprApIppoolPooledPrimDns_Type = InetAddressIPv4
_CfprApIppoolPooledPrimDns_Object = MibTableColumn
cfprApIppoolPooledPrimDns = _CfprApIppoolPooledPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 10),
    _CfprApIppoolPooledPrimDns_Type()
)
cfprApIppoolPooledPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledPrimDns.setDescription("Cisco Firepower ippool:Pooled:primDns managed object property")
_CfprApIppoolPooledSecDns_Type = InetAddressIPv4
_CfprApIppoolPooledSecDns_Object = MibTableColumn
cfprApIppoolPooledSecDns = _CfprApIppoolPooledSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 11),
    _CfprApIppoolPooledSecDns_Type()
)
cfprApIppoolPooledSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledSecDns.setDescription("Cisco Firepower ippool:Pooled:secDns managed object property")
_CfprApIppoolPooledSubnet_Type = InetAddressIPv4
_CfprApIppoolPooledSubnet_Object = MibTableColumn
cfprApIppoolPooledSubnet = _CfprApIppoolPooledSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 8, 1, 12),
    _CfprApIppoolPooledSubnet_Type()
)
cfprApIppoolPooledSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolPooledSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolPooledSubnet.setDescription("Cisco Firepower ippool:Pooled:subnet managed object property")
_CfprApIppoolUniverseTable_Object = MibTable
cfprApIppoolUniverseTable = _CfprApIppoolUniverseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 9)
)
if mibBuilder.loadTexts:
    cfprApIppoolUniverseTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolUniverseTable.setDescription("Cisco Firepower ippool:Universe managed object table")
_CfprApIppoolUniverseEntry_Object = MibTableRow
cfprApIppoolUniverseEntry = _CfprApIppoolUniverseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 9, 1)
)
cfprApIppoolUniverseEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IPPOOL-MIB", "cfprApIppoolUniverseInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIppoolUniverseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolUniverseEntry.setDescription("Entry for the cfprApIppoolUniverseTable table.")
_CfprApIppoolUniverseInstanceId_Type = CfprApManagedObjectId
_CfprApIppoolUniverseInstanceId_Object = MibTableColumn
cfprApIppoolUniverseInstanceId = _CfprApIppoolUniverseInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 9, 1, 1),
    _CfprApIppoolUniverseInstanceId_Type()
)
cfprApIppoolUniverseInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIppoolUniverseInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolUniverseInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIppoolUniverseDn_Type = CfprApManagedObjectDn
_CfprApIppoolUniverseDn_Object = MibTableColumn
cfprApIppoolUniverseDn = _CfprApIppoolUniverseDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 9, 1, 2),
    _CfprApIppoolUniverseDn_Type()
)
cfprApIppoolUniverseDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolUniverseDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolUniverseDn.setDescription("Cisco Firepower ippool:Universe:dn managed object property")
_CfprApIppoolUniverseRn_Type = SnmpAdminString
_CfprApIppoolUniverseRn_Object = MibTableColumn
cfprApIppoolUniverseRn = _CfprApIppoolUniverseRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 41, 9, 1, 3),
    _CfprApIppoolUniverseRn_Type()
)
cfprApIppoolUniverseRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIppoolUniverseRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIppoolUniverseRn.setDescription("Cisco Firepower ippool:Universe:rn managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-IPPOOL-MIB",
    **{"cfprApIppoolObjects": cfprApIppoolObjects,
       "cfprApIppoolAddrTable": cfprApIppoolAddrTable,
       "cfprApIppoolAddrEntry": cfprApIppoolAddrEntry,
       "cfprApIppoolAddrInstanceId": cfprApIppoolAddrInstanceId,
       "cfprApIppoolAddrDn": cfprApIppoolAddrDn,
       "cfprApIppoolAddrRn": cfprApIppoolAddrRn,
       "cfprApIppoolAddrAssigned": cfprApIppoolAddrAssigned,
       "cfprApIppoolAddrAssignedToDn": cfprApIppoolAddrAssignedToDn,
       "cfprApIppoolAddrGlobalAssignedCnt": cfprApIppoolAddrGlobalAssignedCnt,
       "cfprApIppoolAddrGlobalDefinedCnt": cfprApIppoolAddrGlobalDefinedCnt,
       "cfprApIppoolAddrId": cfprApIppoolAddrId,
       "cfprApIppoolAddrOwner": cfprApIppoolAddrOwner,
       "cfprApIppoolBlockTable": cfprApIppoolBlockTable,
       "cfprApIppoolBlockEntry": cfprApIppoolBlockEntry,
       "cfprApIppoolBlockInstanceId": cfprApIppoolBlockInstanceId,
       "cfprApIppoolBlockDn": cfprApIppoolBlockDn,
       "cfprApIppoolBlockRn": cfprApIppoolBlockRn,
       "cfprApIppoolBlockDefGw": cfprApIppoolBlockDefGw,
       "cfprApIppoolBlockFrom": cfprApIppoolBlockFrom,
       "cfprApIppoolBlockPrimDns": cfprApIppoolBlockPrimDns,
       "cfprApIppoolBlockSecDns": cfprApIppoolBlockSecDns,
       "cfprApIppoolBlockSubnet": cfprApIppoolBlockSubnet,
       "cfprApIppoolBlockTo": cfprApIppoolBlockTo,
       "cfprApIppoolIpV6AddrTable": cfprApIppoolIpV6AddrTable,
       "cfprApIppoolIpV6AddrEntry": cfprApIppoolIpV6AddrEntry,
       "cfprApIppoolIpV6AddrInstanceId": cfprApIppoolIpV6AddrInstanceId,
       "cfprApIppoolIpV6AddrDn": cfprApIppoolIpV6AddrDn,
       "cfprApIppoolIpV6AddrRn": cfprApIppoolIpV6AddrRn,
       "cfprApIppoolIpV6AddrAssigned": cfprApIppoolIpV6AddrAssigned,
       "cfprApIppoolIpV6AddrAssignedToDn": cfprApIppoolIpV6AddrAssignedToDn,
       "cfprApIppoolIpV6AddrGlobalAssignedCnt": cfprApIppoolIpV6AddrGlobalAssignedCnt,
       "cfprApIppoolIpV6AddrGlobalDefinedCnt": cfprApIppoolIpV6AddrGlobalDefinedCnt,
       "cfprApIppoolIpV6AddrId": cfprApIppoolIpV6AddrId,
       "cfprApIppoolIpV6AddrOwner": cfprApIppoolIpV6AddrOwner,
       "cfprApIppoolIpV6BlockTable": cfprApIppoolIpV6BlockTable,
       "cfprApIppoolIpV6BlockEntry": cfprApIppoolIpV6BlockEntry,
       "cfprApIppoolIpV6BlockInstanceId": cfprApIppoolIpV6BlockInstanceId,
       "cfprApIppoolIpV6BlockDn": cfprApIppoolIpV6BlockDn,
       "cfprApIppoolIpV6BlockRn": cfprApIppoolIpV6BlockRn,
       "cfprApIppoolIpV6BlockDefGw": cfprApIppoolIpV6BlockDefGw,
       "cfprApIppoolIpV6BlockFrom": cfprApIppoolIpV6BlockFrom,
       "cfprApIppoolIpV6BlockPrefix": cfprApIppoolIpV6BlockPrefix,
       "cfprApIppoolIpV6BlockPrimDns": cfprApIppoolIpV6BlockPrimDns,
       "cfprApIppoolIpV6BlockSecDns": cfprApIppoolIpV6BlockSecDns,
       "cfprApIppoolIpV6BlockTo": cfprApIppoolIpV6BlockTo,
       "cfprApIppoolIpV6PooledTable": cfprApIppoolIpV6PooledTable,
       "cfprApIppoolIpV6PooledEntry": cfprApIppoolIpV6PooledEntry,
       "cfprApIppoolIpV6PooledInstanceId": cfprApIppoolIpV6PooledInstanceId,
       "cfprApIppoolIpV6PooledDn": cfprApIppoolIpV6PooledDn,
       "cfprApIppoolIpV6PooledRn": cfprApIppoolIpV6PooledRn,
       "cfprApIppoolIpV6PooledAssigned": cfprApIppoolIpV6PooledAssigned,
       "cfprApIppoolIpV6PooledAssignedToDn": cfprApIppoolIpV6PooledAssignedToDn,
       "cfprApIppoolIpV6PooledDefGw": cfprApIppoolIpV6PooledDefGw,
       "cfprApIppoolIpV6PooledId": cfprApIppoolIpV6PooledId,
       "cfprApIppoolIpV6PooledPoolableDn": cfprApIppoolIpV6PooledPoolableDn,
       "cfprApIppoolIpV6PooledPrefix": cfprApIppoolIpV6PooledPrefix,
       "cfprApIppoolIpV6PooledPrevAssignedToDn": cfprApIppoolIpV6PooledPrevAssignedToDn,
       "cfprApIppoolIpV6PooledPrimDns": cfprApIppoolIpV6PooledPrimDns,
       "cfprApIppoolIpV6PooledSecDns": cfprApIppoolIpV6PooledSecDns,
       "cfprApIppoolPoolTable": cfprApIppoolPoolTable,
       "cfprApIppoolPoolEntry": cfprApIppoolPoolEntry,
       "cfprApIppoolPoolInstanceId": cfprApIppoolPoolInstanceId,
       "cfprApIppoolPoolDn": cfprApIppoolPoolDn,
       "cfprApIppoolPoolRn": cfprApIppoolPoolRn,
       "cfprApIppoolPoolAssigned": cfprApIppoolPoolAssigned,
       "cfprApIppoolPoolAssignmentOrder": cfprApIppoolPoolAssignmentOrder,
       "cfprApIppoolPoolDescr": cfprApIppoolPoolDescr,
       "cfprApIppoolPoolExtManaged": cfprApIppoolPoolExtManaged,
       "cfprApIppoolPoolGuid": cfprApIppoolPoolGuid,
       "cfprApIppoolPoolIntId": cfprApIppoolPoolIntId,
       "cfprApIppoolPoolIsNetBIOSEnabled": cfprApIppoolPoolIsNetBIOSEnabled,
       "cfprApIppoolPoolName": cfprApIppoolPoolName,
       "cfprApIppoolPoolPolicyLevel": cfprApIppoolPoolPolicyLevel,
       "cfprApIppoolPoolPolicyOwner": cfprApIppoolPoolPolicyOwner,
       "cfprApIppoolPoolSize": cfprApIppoolPoolSize,
       "cfprApIppoolPoolSupportsDHCP": cfprApIppoolPoolSupportsDHCP,
       "cfprApIppoolPoolV4Assigned": cfprApIppoolPoolV4Assigned,
       "cfprApIppoolPoolV4Size": cfprApIppoolPoolV4Size,
       "cfprApIppoolPoolV6Assigned": cfprApIppoolPoolV6Assigned,
       "cfprApIppoolPoolV6Size": cfprApIppoolPoolV6Size,
       "cfprApIppoolPoolableTable": cfprApIppoolPoolableTable,
       "cfprApIppoolPoolableEntry": cfprApIppoolPoolableEntry,
       "cfprApIppoolPoolableInstanceId": cfprApIppoolPoolableInstanceId,
       "cfprApIppoolPoolableDn": cfprApIppoolPoolableDn,
       "cfprApIppoolPoolableRn": cfprApIppoolPoolableRn,
       "cfprApIppoolPoolableId": cfprApIppoolPoolableId,
       "cfprApIppoolPoolablePoolDn": cfprApIppoolPoolablePoolDn,
       "cfprApIppoolPooledTable": cfprApIppoolPooledTable,
       "cfprApIppoolPooledEntry": cfprApIppoolPooledEntry,
       "cfprApIppoolPooledInstanceId": cfprApIppoolPooledInstanceId,
       "cfprApIppoolPooledDn": cfprApIppoolPooledDn,
       "cfprApIppoolPooledRn": cfprApIppoolPooledRn,
       "cfprApIppoolPooledAssigned": cfprApIppoolPooledAssigned,
       "cfprApIppoolPooledAssignedToDn": cfprApIppoolPooledAssignedToDn,
       "cfprApIppoolPooledDefGw": cfprApIppoolPooledDefGw,
       "cfprApIppoolPooledId": cfprApIppoolPooledId,
       "cfprApIppoolPooledPoolableDn": cfprApIppoolPooledPoolableDn,
       "cfprApIppoolPooledPrevAssignedToDn": cfprApIppoolPooledPrevAssignedToDn,
       "cfprApIppoolPooledPrimDns": cfprApIppoolPooledPrimDns,
       "cfprApIppoolPooledSecDns": cfprApIppoolPooledSecDns,
       "cfprApIppoolPooledSubnet": cfprApIppoolPooledSubnet,
       "cfprApIppoolUniverseTable": cfprApIppoolUniverseTable,
       "cfprApIppoolUniverseEntry": cfprApIppoolUniverseEntry,
       "cfprApIppoolUniverseInstanceId": cfprApIppoolUniverseInstanceId,
       "cfprApIppoolUniverseDn": cfprApIppoolUniverseDn,
       "cfprApIppoolUniverseRn": cfprApIppoolUniverseRn}
)
