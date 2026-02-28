# SNMP MIB module (CISCO-FIREPOWER-DHCP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-DHCP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:24:07 2026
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

cfprDhcpObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15)
)
if mibBuilder.loadTexts:
    cfprDhcpObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprDhcpObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprDhcpObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprDhcpObjects.setDescription("MIB representation of the Cisco Firepower DHCP management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprDhcpAcquiredTable_Object = MibTable
cfprDhcpAcquiredTable = _CfprDhcpAcquiredTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1)
)
if mibBuilder.loadTexts:
    cfprDhcpAcquiredTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredTable.setDescription("Cisco Firepower dhcp:Acquired managed object table")
_CfprDhcpAcquiredEntry_Object = MibTableRow
cfprDhcpAcquiredEntry = _CfprDhcpAcquiredEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1, 1)
)
cfprDhcpAcquiredEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-DHCP-MIB", "cfprDhcpAcquiredInstanceId"),
)
if mibBuilder.loadTexts:
    cfprDhcpAcquiredEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredEntry.setDescription("Entry for the cfprDhcpAcquiredTable table.")
_CfprDhcpAcquiredInstanceId_Type = CfprManagedObjectId
_CfprDhcpAcquiredInstanceId_Object = MibTableColumn
cfprDhcpAcquiredInstanceId = _CfprDhcpAcquiredInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1, 1, 1),
    _CfprDhcpAcquiredInstanceId_Type()
)
cfprDhcpAcquiredInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredInstanceId.setDescription("Instance identifier of the managed object.")
_CfprDhcpAcquiredDn_Type = CfprManagedObjectDn
_CfprDhcpAcquiredDn_Object = MibTableColumn
cfprDhcpAcquiredDn = _CfprDhcpAcquiredDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1, 1, 2),
    _CfprDhcpAcquiredDn_Type()
)
cfprDhcpAcquiredDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredDn.setDescription("Cisco Firepower dhcp:Acquired:dn managed object property")
_CfprDhcpAcquiredRn_Type = SnmpAdminString
_CfprDhcpAcquiredRn_Object = MibTableColumn
cfprDhcpAcquiredRn = _CfprDhcpAcquiredRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1, 1, 3),
    _CfprDhcpAcquiredRn_Type()
)
cfprDhcpAcquiredRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredRn.setDescription("Cisco Firepower dhcp:Acquired:rn managed object property")
_CfprDhcpAcquiredAcqts_Type = DateAndTime
_CfprDhcpAcquiredAcqts_Object = MibTableColumn
cfprDhcpAcquiredAcqts = _CfprDhcpAcquiredAcqts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1, 1, 4),
    _CfprDhcpAcquiredAcqts_Type()
)
cfprDhcpAcquiredAcqts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredAcqts.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredAcqts.setDescription("Cisco Firepower dhcp:Acquired:acqts managed object property")
_CfprDhcpAcquiredCookie_Type = SnmpAdminString
_CfprDhcpAcquiredCookie_Object = MibTableColumn
cfprDhcpAcquiredCookie = _CfprDhcpAcquiredCookie_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1, 1, 5),
    _CfprDhcpAcquiredCookie_Type()
)
cfprDhcpAcquiredCookie.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredCookie.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredCookie.setDescription("Cisco Firepower dhcp:Acquired:cookie managed object property")
_CfprDhcpAcquiredEnds_Type = DateAndTime
_CfprDhcpAcquiredEnds_Object = MibTableColumn
cfprDhcpAcquiredEnds = _CfprDhcpAcquiredEnds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1, 1, 6),
    _CfprDhcpAcquiredEnds_Type()
)
cfprDhcpAcquiredEnds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredEnds.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredEnds.setDescription("Cisco Firepower dhcp:Acquired:ends managed object property")
_CfprDhcpAcquiredIp_Type = InetAddressIPv4
_CfprDhcpAcquiredIp_Object = MibTableColumn
cfprDhcpAcquiredIp = _CfprDhcpAcquiredIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1, 1, 7),
    _CfprDhcpAcquiredIp_Type()
)
cfprDhcpAcquiredIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredIp.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredIp.setDescription("Cisco Firepower dhcp:Acquired:ip managed object property")
_CfprDhcpAcquiredMac_Type = MacAddress
_CfprDhcpAcquiredMac_Object = MibTableColumn
cfprDhcpAcquiredMac = _CfprDhcpAcquiredMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1, 1, 8),
    _CfprDhcpAcquiredMac_Type()
)
cfprDhcpAcquiredMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredMac.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredMac.setDescription("Cisco Firepower dhcp:Acquired:mac managed object property")
_CfprDhcpAcquiredSysId_Type = SnmpAdminString
_CfprDhcpAcquiredSysId_Object = MibTableColumn
cfprDhcpAcquiredSysId = _CfprDhcpAcquiredSysId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 1, 1, 9),
    _CfprDhcpAcquiredSysId_Type()
)
cfprDhcpAcquiredSysId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredSysId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpAcquiredSysId.setDescription("Cisco Firepower dhcp:Acquired:sysId managed object property")
_CfprDhcpInstTable_Object = MibTable
cfprDhcpInstTable = _CfprDhcpInstTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 2)
)
if mibBuilder.loadTexts:
    cfprDhcpInstTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpInstTable.setDescription("Cisco Firepower dhcp:Inst managed object table")
_CfprDhcpInstEntry_Object = MibTableRow
cfprDhcpInstEntry = _CfprDhcpInstEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 2, 1)
)
cfprDhcpInstEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-DHCP-MIB", "cfprDhcpInstInstanceId"),
)
if mibBuilder.loadTexts:
    cfprDhcpInstEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpInstEntry.setDescription("Entry for the cfprDhcpInstTable table.")
_CfprDhcpInstInstanceId_Type = CfprManagedObjectId
_CfprDhcpInstInstanceId_Object = MibTableColumn
cfprDhcpInstInstanceId = _CfprDhcpInstInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 2, 1, 1),
    _CfprDhcpInstInstanceId_Type()
)
cfprDhcpInstInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprDhcpInstInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpInstInstanceId.setDescription("Instance identifier of the managed object.")
_CfprDhcpInstDn_Type = CfprManagedObjectDn
_CfprDhcpInstDn_Object = MibTableColumn
cfprDhcpInstDn = _CfprDhcpInstDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 2, 1, 2),
    _CfprDhcpInstDn_Type()
)
cfprDhcpInstDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpInstDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpInstDn.setDescription("Cisco Firepower dhcp:Inst:dn managed object property")
_CfprDhcpInstRn_Type = SnmpAdminString
_CfprDhcpInstRn_Object = MibTableColumn
cfprDhcpInstRn = _CfprDhcpInstRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 2, 1, 3),
    _CfprDhcpInstRn_Type()
)
cfprDhcpInstRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpInstRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpInstRn.setDescription("Cisco Firepower dhcp:Inst:rn managed object property")
_CfprDhcpLeaseTable_Object = MibTable
cfprDhcpLeaseTable = _CfprDhcpLeaseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3)
)
if mibBuilder.loadTexts:
    cfprDhcpLeaseTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseTable.setDescription("Cisco Firepower dhcp:Lease managed object table")
_CfprDhcpLeaseEntry_Object = MibTableRow
cfprDhcpLeaseEntry = _CfprDhcpLeaseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1)
)
cfprDhcpLeaseEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-DHCP-MIB", "cfprDhcpLeaseInstanceId"),
)
if mibBuilder.loadTexts:
    cfprDhcpLeaseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseEntry.setDescription("Entry for the cfprDhcpLeaseTable table.")
_CfprDhcpLeaseInstanceId_Type = CfprManagedObjectId
_CfprDhcpLeaseInstanceId_Object = MibTableColumn
cfprDhcpLeaseInstanceId = _CfprDhcpLeaseInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 1),
    _CfprDhcpLeaseInstanceId_Type()
)
cfprDhcpLeaseInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprDhcpLeaseInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseInstanceId.setDescription("Instance identifier of the managed object.")
_CfprDhcpLeaseDn_Type = CfprManagedObjectDn
_CfprDhcpLeaseDn_Object = MibTableColumn
cfprDhcpLeaseDn = _CfprDhcpLeaseDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 2),
    _CfprDhcpLeaseDn_Type()
)
cfprDhcpLeaseDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpLeaseDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseDn.setDescription("Cisco Firepower dhcp:Lease:dn managed object property")
_CfprDhcpLeaseRn_Type = SnmpAdminString
_CfprDhcpLeaseRn_Object = MibTableColumn
cfprDhcpLeaseRn = _CfprDhcpLeaseRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 3),
    _CfprDhcpLeaseRn_Type()
)
cfprDhcpLeaseRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpLeaseRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseRn.setDescription("Cisco Firepower dhcp:Lease:rn managed object property")
_CfprDhcpLeaseCliId_Type = SnmpAdminString
_CfprDhcpLeaseCliId_Object = MibTableColumn
cfprDhcpLeaseCliId = _CfprDhcpLeaseCliId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 4),
    _CfprDhcpLeaseCliId_Type()
)
cfprDhcpLeaseCliId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpLeaseCliId.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseCliId.setDescription("Cisco Firepower dhcp:Lease:cliId managed object property")
_CfprDhcpLeaseCookie_Type = SnmpAdminString
_CfprDhcpLeaseCookie_Object = MibTableColumn
cfprDhcpLeaseCookie = _CfprDhcpLeaseCookie_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 5),
    _CfprDhcpLeaseCookie_Type()
)
cfprDhcpLeaseCookie.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpLeaseCookie.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseCookie.setDescription("Cisco Firepower dhcp:Lease:cookie managed object property")
_CfprDhcpLeaseEnds_Type = DateAndTime
_CfprDhcpLeaseEnds_Object = MibTableColumn
cfprDhcpLeaseEnds = _CfprDhcpLeaseEnds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 6),
    _CfprDhcpLeaseEnds_Type()
)
cfprDhcpLeaseEnds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpLeaseEnds.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseEnds.setDescription("Cisco Firepower dhcp:Lease:ends managed object property")
_CfprDhcpLeaseHostname_Type = SnmpAdminString
_CfprDhcpLeaseHostname_Object = MibTableColumn
cfprDhcpLeaseHostname = _CfprDhcpLeaseHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 7),
    _CfprDhcpLeaseHostname_Type()
)
cfprDhcpLeaseHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpLeaseHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseHostname.setDescription("Cisco Firepower dhcp:Lease:hostname managed object property")
_CfprDhcpLeaseIntf_Type = SnmpAdminString
_CfprDhcpLeaseIntf_Object = MibTableColumn
cfprDhcpLeaseIntf = _CfprDhcpLeaseIntf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 8),
    _CfprDhcpLeaseIntf_Type()
)
cfprDhcpLeaseIntf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpLeaseIntf.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseIntf.setDescription("Cisco Firepower dhcp:Lease:intf managed object property")
_CfprDhcpLeaseIp_Type = InetAddressIPv4
_CfprDhcpLeaseIp_Object = MibTableColumn
cfprDhcpLeaseIp = _CfprDhcpLeaseIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 9),
    _CfprDhcpLeaseIp_Type()
)
cfprDhcpLeaseIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpLeaseIp.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseIp.setDescription("Cisco Firepower dhcp:Lease:ip managed object property")
_CfprDhcpLeaseMac_Type = MacAddress
_CfprDhcpLeaseMac_Object = MibTableColumn
cfprDhcpLeaseMac = _CfprDhcpLeaseMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 10),
    _CfprDhcpLeaseMac_Type()
)
cfprDhcpLeaseMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpLeaseMac.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseMac.setDescription("Cisco Firepower dhcp:Lease:mac managed object property")
_CfprDhcpLeaseStarts_Type = DateAndTime
_CfprDhcpLeaseStarts_Object = MibTableColumn
cfprDhcpLeaseStarts = _CfprDhcpLeaseStarts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 15, 3, 1, 11),
    _CfprDhcpLeaseStarts_Type()
)
cfprDhcpLeaseStarts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprDhcpLeaseStarts.setStatus("current")
if mibBuilder.loadTexts:
    cfprDhcpLeaseStarts.setDescription("Cisco Firepower dhcp:Lease:starts managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-DHCP-MIB",
    **{"cfprDhcpObjects": cfprDhcpObjects,
       "cfprDhcpAcquiredTable": cfprDhcpAcquiredTable,
       "cfprDhcpAcquiredEntry": cfprDhcpAcquiredEntry,
       "cfprDhcpAcquiredInstanceId": cfprDhcpAcquiredInstanceId,
       "cfprDhcpAcquiredDn": cfprDhcpAcquiredDn,
       "cfprDhcpAcquiredRn": cfprDhcpAcquiredRn,
       "cfprDhcpAcquiredAcqts": cfprDhcpAcquiredAcqts,
       "cfprDhcpAcquiredCookie": cfprDhcpAcquiredCookie,
       "cfprDhcpAcquiredEnds": cfprDhcpAcquiredEnds,
       "cfprDhcpAcquiredIp": cfprDhcpAcquiredIp,
       "cfprDhcpAcquiredMac": cfprDhcpAcquiredMac,
       "cfprDhcpAcquiredSysId": cfprDhcpAcquiredSysId,
       "cfprDhcpInstTable": cfprDhcpInstTable,
       "cfprDhcpInstEntry": cfprDhcpInstEntry,
       "cfprDhcpInstInstanceId": cfprDhcpInstInstanceId,
       "cfprDhcpInstDn": cfprDhcpInstDn,
       "cfprDhcpInstRn": cfprDhcpInstRn,
       "cfprDhcpLeaseTable": cfprDhcpLeaseTable,
       "cfprDhcpLeaseEntry": cfprDhcpLeaseEntry,
       "cfprDhcpLeaseInstanceId": cfprDhcpLeaseInstanceId,
       "cfprDhcpLeaseDn": cfprDhcpLeaseDn,
       "cfprDhcpLeaseRn": cfprDhcpLeaseRn,
       "cfprDhcpLeaseCliId": cfprDhcpLeaseCliId,
       "cfprDhcpLeaseCookie": cfprDhcpLeaseCookie,
       "cfprDhcpLeaseEnds": cfprDhcpLeaseEnds,
       "cfprDhcpLeaseHostname": cfprDhcpLeaseHostname,
       "cfprDhcpLeaseIntf": cfprDhcpLeaseIntf,
       "cfprDhcpLeaseIp": cfprDhcpLeaseIp,
       "cfprDhcpLeaseMac": cfprDhcpLeaseMac,
       "cfprDhcpLeaseStarts": cfprDhcpLeaseStarts}
)
