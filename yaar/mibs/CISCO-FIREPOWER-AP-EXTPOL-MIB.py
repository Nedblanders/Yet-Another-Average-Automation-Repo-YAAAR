# SNMP MIB module (CISCO-FIREPOWER-AP-EXTPOL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-EXTPOL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:20:26 2026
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

(CfprApConditionRemoteInvRslt,
 CfprApExtpolAppCapability,
 CfprApExtpolConnProtocol,
 CfprApExtpolConnType,
 CfprApExtpolConnectorOperState,
 CfprApExtpolEpFsmCurrentFsm,
 CfprApExtpolEpFsmStageName,
 CfprApExtpolEpFsmTaskItem,
 CfprApExtpolProviderFsmCurrentFsm,
 CfprApExtpolProviderFsmStageName,
 CfprApExtpolProviderFsmTaskItem,
 CfprApExtpolRegistryFsmCurrentFsm,
 CfprApExtpolRegistryFsmStageName,
 CfprApExtpolRegistryFsmTaskItem,
 CfprApExtpolState,
 CfprApExtpolSuspendState,
 CfprApFsmCompletion,
 CfprApFsmFlags,
 CfprApFsmFsmStageStatus) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApConditionRemoteInvRslt",
    "CfprApExtpolAppCapability",
    "CfprApExtpolConnProtocol",
    "CfprApExtpolConnType",
    "CfprApExtpolConnectorOperState",
    "CfprApExtpolEpFsmCurrentFsm",
    "CfprApExtpolEpFsmStageName",
    "CfprApExtpolEpFsmTaskItem",
    "CfprApExtpolProviderFsmCurrentFsm",
    "CfprApExtpolProviderFsmStageName",
    "CfprApExtpolProviderFsmTaskItem",
    "CfprApExtpolRegistryFsmCurrentFsm",
    "CfprApExtpolRegistryFsmStageName",
    "CfprApExtpolRegistryFsmTaskItem",
    "CfprApExtpolState",
    "CfprApExtpolSuspendState",
    "CfprApFsmCompletion",
    "CfprApFsmFlags",
    "CfprApFsmFsmStageStatus")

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

cfprApExtpolObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24)
)
if mibBuilder.loadTexts:
    cfprApExtpolObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApExtpolObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApExtpolObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApExtpolObjects.setDescription("MIB representation of the Cisco Firepower EXTPOL management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApExtpolClientTable_Object = MibTable
cfprApExtpolClientTable = _CfprApExtpolClientTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1)
)
if mibBuilder.loadTexts:
    cfprApExtpolClientTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientTable.setDescription("Cisco Firepower extpol:Client managed object table")
_CfprApExtpolClientEntry_Object = MibTableRow
cfprApExtpolClientEntry = _CfprApExtpolClientEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1)
)
cfprApExtpolClientEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolClientInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolClientEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientEntry.setDescription("Entry for the cfprApExtpolClientTable table.")
_CfprApExtpolClientInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolClientInstanceId_Object = MibTableColumn
cfprApExtpolClientInstanceId = _CfprApExtpolClientInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 1),
    _CfprApExtpolClientInstanceId_Type()
)
cfprApExtpolClientInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolClientInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolClientDn_Type = CfprApManagedObjectDn
_CfprApExtpolClientDn_Object = MibTableColumn
cfprApExtpolClientDn = _CfprApExtpolClientDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 2),
    _CfprApExtpolClientDn_Type()
)
cfprApExtpolClientDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientDn.setDescription("Cisco Firepower extpol:Client:dn managed object property")
_CfprApExtpolClientRn_Type = SnmpAdminString
_CfprApExtpolClientRn_Object = MibTableColumn
cfprApExtpolClientRn = _CfprApExtpolClientRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 3),
    _CfprApExtpolClientRn_Type()
)
cfprApExtpolClientRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientRn.setDescription("Cisco Firepower extpol:Client:rn managed object property")
_CfprApExtpolClientCapability_Type = CfprApExtpolAppCapability
_CfprApExtpolClientCapability_Object = MibTableColumn
cfprApExtpolClientCapability = _CfprApExtpolClientCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 4),
    _CfprApExtpolClientCapability_Type()
)
cfprApExtpolClientCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientCapability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientCapability.setDescription("Cisco Firepower extpol:Client:capability managed object property")
_CfprApExtpolClientConnProtocol_Type = CfprApExtpolConnProtocol
_CfprApExtpolClientConnProtocol_Object = MibTableColumn
cfprApExtpolClientConnProtocol = _CfprApExtpolClientConnProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 5),
    _CfprApExtpolClientConnProtocol_Type()
)
cfprApExtpolClientConnProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientConnProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientConnProtocol.setDescription("Cisco Firepower extpol:Client:connProtocol managed object property")
_CfprApExtpolClientDescr_Type = SnmpAdminString
_CfprApExtpolClientDescr_Object = MibTableColumn
cfprApExtpolClientDescr = _CfprApExtpolClientDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 6),
    _CfprApExtpolClientDescr_Type()
)
cfprApExtpolClientDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientDescr.setDescription("Cisco Firepower extpol:Client:descr managed object property")
_CfprApExtpolClientGracePeriodUsed_Type = Unsigned64
_CfprApExtpolClientGracePeriodUsed_Object = MibTableColumn
cfprApExtpolClientGracePeriodUsed = _CfprApExtpolClientGracePeriodUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 7),
    _CfprApExtpolClientGracePeriodUsed_Type()
)
cfprApExtpolClientGracePeriodUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientGracePeriodUsed.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientGracePeriodUsed.setDescription("Cisco Firepower extpol:Client:gracePeriodUsed managed object property")
_CfprApExtpolClientGuid_Type = SnmpAdminString
_CfprApExtpolClientGuid_Object = MibTableColumn
cfprApExtpolClientGuid = _CfprApExtpolClientGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 8),
    _CfprApExtpolClientGuid_Type()
)
cfprApExtpolClientGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientGuid.setDescription("Cisco Firepower extpol:Client:guid managed object property")
_CfprApExtpolClientHost_Type = SnmpAdminString
_CfprApExtpolClientHost_Object = MibTableColumn
cfprApExtpolClientHost = _CfprApExtpolClientHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 9),
    _CfprApExtpolClientHost_Type()
)
cfprApExtpolClientHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientHost.setDescription("Cisco Firepower extpol:Client:host managed object property")
_CfprApExtpolClientId_Type = Gauge32
_CfprApExtpolClientId_Object = MibTableColumn
cfprApExtpolClientId = _CfprApExtpolClientId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 10),
    _CfprApExtpolClientId_Type()
)
cfprApExtpolClientId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientId.setDescription("Cisco Firepower extpol:Client:id managed object property")
_CfprApExtpolClientInterest_Type = CfprApExtpolAppCapability
_CfprApExtpolClientInterest_Object = MibTableColumn
cfprApExtpolClientInterest = _CfprApExtpolClientInterest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 11),
    _CfprApExtpolClientInterest_Type()
)
cfprApExtpolClientInterest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientInterest.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientInterest.setDescription("Cisco Firepower extpol:Client:interest managed object property")
_CfprApExtpolClientIp_Type = InetAddressIPv4
_CfprApExtpolClientIp_Object = MibTableColumn
cfprApExtpolClientIp = _CfprApExtpolClientIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 12),
    _CfprApExtpolClientIp_Type()
)
cfprApExtpolClientIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientIp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientIp.setDescription("Cisco Firepower extpol:Client:ip managed object property")
_CfprApExtpolClientIpv6_Type = InetAddressIPv6
_CfprApExtpolClientIpv6_Object = MibTableColumn
cfprApExtpolClientIpv6 = _CfprApExtpolClientIpv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 13),
    _CfprApExtpolClientIpv6_Type()
)
cfprApExtpolClientIpv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientIpv6.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientIpv6.setDescription("Cisco Firepower extpol:Client:ipv6 managed object property")
_CfprApExtpolClientLastPollTs_Type = DateAndTime
_CfprApExtpolClientLastPollTs_Object = MibTableColumn
cfprApExtpolClientLastPollTs = _CfprApExtpolClientLastPollTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 14),
    _CfprApExtpolClientLastPollTs_Type()
)
cfprApExtpolClientLastPollTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientLastPollTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientLastPollTs.setDescription("Cisco Firepower extpol:Client:lastPollTs managed object property")
_CfprApExtpolClientLicState_Type = CfprApExtpolState
_CfprApExtpolClientLicState_Object = MibTableColumn
cfprApExtpolClientLicState = _CfprApExtpolClientLicState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 15),
    _CfprApExtpolClientLicState_Type()
)
cfprApExtpolClientLicState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientLicState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientLicState.setDescription("Cisco Firepower extpol:Client:licState managed object property")
_CfprApExtpolClientName_Type = SnmpAdminString
_CfprApExtpolClientName_Object = MibTableColumn
cfprApExtpolClientName = _CfprApExtpolClientName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 16),
    _CfprApExtpolClientName_Type()
)
cfprApExtpolClientName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientName.setDescription("Cisco Firepower extpol:Client:name managed object property")
_CfprApExtpolClientOperState_Type = CfprApExtpolConnectorOperState
_CfprApExtpolClientOperState_Object = MibTableColumn
cfprApExtpolClientOperState = _CfprApExtpolClientOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 17),
    _CfprApExtpolClientOperState_Type()
)
cfprApExtpolClientOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientOperState.setDescription("Cisco Firepower extpol:Client:operState managed object property")
_CfprApExtpolClientOwner_Type = SnmpAdminString
_CfprApExtpolClientOwner_Object = MibTableColumn
cfprApExtpolClientOwner = _CfprApExtpolClientOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 18),
    _CfprApExtpolClientOwner_Type()
)
cfprApExtpolClientOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientOwner.setDescription("Cisco Firepower extpol:Client:owner managed object property")
_CfprApExtpolClientSite_Type = SnmpAdminString
_CfprApExtpolClientSite_Object = MibTableColumn
cfprApExtpolClientSite = _CfprApExtpolClientSite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 19),
    _CfprApExtpolClientSite_Type()
)
cfprApExtpolClientSite.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientSite.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientSite.setDescription("Cisco Firepower extpol:Client:site managed object property")
_CfprApExtpolClientSuspendState_Type = CfprApExtpolSuspendState
_CfprApExtpolClientSuspendState_Object = MibTableColumn
cfprApExtpolClientSuspendState = _CfprApExtpolClientSuspendState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 20),
    _CfprApExtpolClientSuspendState_Type()
)
cfprApExtpolClientSuspendState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientSuspendState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientSuspendState.setDescription("Cisco Firepower extpol:Client:suspendState managed object property")
_CfprApExtpolClientType_Type = CfprApExtpolConnType
_CfprApExtpolClientType_Object = MibTableColumn
cfprApExtpolClientType = _CfprApExtpolClientType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 21),
    _CfprApExtpolClientType_Type()
)
cfprApExtpolClientType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientType.setDescription("Cisco Firepower extpol:Client:type managed object property")
_CfprApExtpolClientVersion_Type = SnmpAdminString
_CfprApExtpolClientVersion_Object = MibTableColumn
cfprApExtpolClientVersion = _CfprApExtpolClientVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 1, 1, 22),
    _CfprApExtpolClientVersion_Type()
)
cfprApExtpolClientVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientVersion.setDescription("Cisco Firepower extpol:Client:version managed object property")
_CfprApExtpolClientContTable_Object = MibTable
cfprApExtpolClientContTable = _CfprApExtpolClientContTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 2)
)
if mibBuilder.loadTexts:
    cfprApExtpolClientContTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientContTable.setDescription("Cisco Firepower extpol:ClientCont managed object table")
_CfprApExtpolClientContEntry_Object = MibTableRow
cfprApExtpolClientContEntry = _CfprApExtpolClientContEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 2, 1)
)
cfprApExtpolClientContEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolClientContInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolClientContEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientContEntry.setDescription("Entry for the cfprApExtpolClientContTable table.")
_CfprApExtpolClientContInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolClientContInstanceId_Object = MibTableColumn
cfprApExtpolClientContInstanceId = _CfprApExtpolClientContInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 2, 1, 1),
    _CfprApExtpolClientContInstanceId_Type()
)
cfprApExtpolClientContInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolClientContInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientContInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolClientContDn_Type = CfprApManagedObjectDn
_CfprApExtpolClientContDn_Object = MibTableColumn
cfprApExtpolClientContDn = _CfprApExtpolClientContDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 2, 1, 2),
    _CfprApExtpolClientContDn_Type()
)
cfprApExtpolClientContDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientContDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientContDn.setDescription("Cisco Firepower extpol:ClientCont:dn managed object property")
_CfprApExtpolClientContRn_Type = SnmpAdminString
_CfprApExtpolClientContRn_Object = MibTableColumn
cfprApExtpolClientContRn = _CfprApExtpolClientContRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 2, 1, 3),
    _CfprApExtpolClientContRn_Type()
)
cfprApExtpolClientContRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientContRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientContRn.setDescription("Cisco Firepower extpol:ClientCont:rn managed object property")
_CfprApExtpolClientContGenNum_Type = Gauge32
_CfprApExtpolClientContGenNum_Object = MibTableColumn
cfprApExtpolClientContGenNum = _CfprApExtpolClientContGenNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 2, 1, 4),
    _CfprApExtpolClientContGenNum_Type()
)
cfprApExtpolClientContGenNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolClientContGenNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolClientContGenNum.setDescription("Cisco Firepower extpol:ClientCont:genNum managed object property")
_CfprApExtpolControllerTable_Object = MibTable
cfprApExtpolControllerTable = _CfprApExtpolControllerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3)
)
if mibBuilder.loadTexts:
    cfprApExtpolControllerTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerTable.setDescription("Cisco Firepower extpol:Controller managed object table")
_CfprApExtpolControllerEntry_Object = MibTableRow
cfprApExtpolControllerEntry = _CfprApExtpolControllerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1)
)
cfprApExtpolControllerEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolControllerInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolControllerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerEntry.setDescription("Entry for the cfprApExtpolControllerTable table.")
_CfprApExtpolControllerInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolControllerInstanceId_Object = MibTableColumn
cfprApExtpolControllerInstanceId = _CfprApExtpolControllerInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 1),
    _CfprApExtpolControllerInstanceId_Type()
)
cfprApExtpolControllerInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolControllerInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolControllerDn_Type = CfprApManagedObjectDn
_CfprApExtpolControllerDn_Object = MibTableColumn
cfprApExtpolControllerDn = _CfprApExtpolControllerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 2),
    _CfprApExtpolControllerDn_Type()
)
cfprApExtpolControllerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerDn.setDescription("Cisco Firepower extpol:Controller:dn managed object property")
_CfprApExtpolControllerRn_Type = SnmpAdminString
_CfprApExtpolControllerRn_Object = MibTableColumn
cfprApExtpolControllerRn = _CfprApExtpolControllerRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 3),
    _CfprApExtpolControllerRn_Type()
)
cfprApExtpolControllerRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerRn.setDescription("Cisco Firepower extpol:Controller:rn managed object property")
_CfprApExtpolControllerCapability_Type = CfprApExtpolAppCapability
_CfprApExtpolControllerCapability_Object = MibTableColumn
cfprApExtpolControllerCapability = _CfprApExtpolControllerCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 4),
    _CfprApExtpolControllerCapability_Type()
)
cfprApExtpolControllerCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerCapability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerCapability.setDescription("Cisco Firepower extpol:Controller:capability managed object property")
_CfprApExtpolControllerConnProtocol_Type = CfprApExtpolConnProtocol
_CfprApExtpolControllerConnProtocol_Object = MibTableColumn
cfprApExtpolControllerConnProtocol = _CfprApExtpolControllerConnProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 5),
    _CfprApExtpolControllerConnProtocol_Type()
)
cfprApExtpolControllerConnProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerConnProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerConnProtocol.setDescription("Cisco Firepower extpol:Controller:connProtocol managed object property")
_CfprApExtpolControllerHost_Type = SnmpAdminString
_CfprApExtpolControllerHost_Object = MibTableColumn
cfprApExtpolControllerHost = _CfprApExtpolControllerHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 6),
    _CfprApExtpolControllerHost_Type()
)
cfprApExtpolControllerHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerHost.setDescription("Cisco Firepower extpol:Controller:host managed object property")
_CfprApExtpolControllerId_Type = Gauge32
_CfprApExtpolControllerId_Object = MibTableColumn
cfprApExtpolControllerId = _CfprApExtpolControllerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 7),
    _CfprApExtpolControllerId_Type()
)
cfprApExtpolControllerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerId.setDescription("Cisco Firepower extpol:Controller:id managed object property")
_CfprApExtpolControllerInterest_Type = CfprApExtpolAppCapability
_CfprApExtpolControllerInterest_Object = MibTableColumn
cfprApExtpolControllerInterest = _CfprApExtpolControllerInterest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 8),
    _CfprApExtpolControllerInterest_Type()
)
cfprApExtpolControllerInterest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerInterest.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerInterest.setDescription("Cisco Firepower extpol:Controller:interest managed object property")
_CfprApExtpolControllerIp_Type = InetAddressIPv4
_CfprApExtpolControllerIp_Object = MibTableColumn
cfprApExtpolControllerIp = _CfprApExtpolControllerIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 9),
    _CfprApExtpolControllerIp_Type()
)
cfprApExtpolControllerIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerIp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerIp.setDescription("Cisco Firepower extpol:Controller:ip managed object property")
_CfprApExtpolControllerIpv6_Type = InetAddressIPv6
_CfprApExtpolControllerIpv6_Object = MibTableColumn
cfprApExtpolControllerIpv6 = _CfprApExtpolControllerIpv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 10),
    _CfprApExtpolControllerIpv6_Type()
)
cfprApExtpolControllerIpv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerIpv6.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerIpv6.setDescription("Cisco Firepower extpol:Controller:ipv6 managed object property")
_CfprApExtpolControllerLastPollTs_Type = DateAndTime
_CfprApExtpolControllerLastPollTs_Object = MibTableColumn
cfprApExtpolControllerLastPollTs = _CfprApExtpolControllerLastPollTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 11),
    _CfprApExtpolControllerLastPollTs_Type()
)
cfprApExtpolControllerLastPollTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerLastPollTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerLastPollTs.setDescription("Cisco Firepower extpol:Controller:lastPollTs managed object property")
_CfprApExtpolControllerName_Type = SnmpAdminString
_CfprApExtpolControllerName_Object = MibTableColumn
cfprApExtpolControllerName = _CfprApExtpolControllerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 12),
    _CfprApExtpolControllerName_Type()
)
cfprApExtpolControllerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerName.setDescription("Cisco Firepower extpol:Controller:name managed object property")
_CfprApExtpolControllerOperState_Type = CfprApExtpolConnectorOperState
_CfprApExtpolControllerOperState_Object = MibTableColumn
cfprApExtpolControllerOperState = _CfprApExtpolControllerOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 13),
    _CfprApExtpolControllerOperState_Type()
)
cfprApExtpolControllerOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerOperState.setDescription("Cisco Firepower extpol:Controller:operState managed object property")
_CfprApExtpolControllerType_Type = CfprApExtpolConnType
_CfprApExtpolControllerType_Object = MibTableColumn
cfprApExtpolControllerType = _CfprApExtpolControllerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 14),
    _CfprApExtpolControllerType_Type()
)
cfprApExtpolControllerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerType.setDescription("Cisco Firepower extpol:Controller:type managed object property")
_CfprApExtpolControllerVersion_Type = SnmpAdminString
_CfprApExtpolControllerVersion_Object = MibTableColumn
cfprApExtpolControllerVersion = _CfprApExtpolControllerVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 3, 1, 15),
    _CfprApExtpolControllerVersion_Type()
)
cfprApExtpolControllerVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerVersion.setDescription("Cisco Firepower extpol:Controller:version managed object property")
_CfprApExtpolControllerContTable_Object = MibTable
cfprApExtpolControllerContTable = _CfprApExtpolControllerContTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 4)
)
if mibBuilder.loadTexts:
    cfprApExtpolControllerContTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerContTable.setDescription("Cisco Firepower extpol:ControllerCont managed object table")
_CfprApExtpolControllerContEntry_Object = MibTableRow
cfprApExtpolControllerContEntry = _CfprApExtpolControllerContEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 4, 1)
)
cfprApExtpolControllerContEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolControllerContInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolControllerContEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerContEntry.setDescription("Entry for the cfprApExtpolControllerContTable table.")
_CfprApExtpolControllerContInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolControllerContInstanceId_Object = MibTableColumn
cfprApExtpolControllerContInstanceId = _CfprApExtpolControllerContInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 4, 1, 1),
    _CfprApExtpolControllerContInstanceId_Type()
)
cfprApExtpolControllerContInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolControllerContInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerContInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolControllerContDn_Type = CfprApManagedObjectDn
_CfprApExtpolControllerContDn_Object = MibTableColumn
cfprApExtpolControllerContDn = _CfprApExtpolControllerContDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 4, 1, 2),
    _CfprApExtpolControllerContDn_Type()
)
cfprApExtpolControllerContDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerContDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerContDn.setDescription("Cisco Firepower extpol:ControllerCont:dn managed object property")
_CfprApExtpolControllerContRn_Type = SnmpAdminString
_CfprApExtpolControllerContRn_Object = MibTableColumn
cfprApExtpolControllerContRn = _CfprApExtpolControllerContRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 4, 1, 3),
    _CfprApExtpolControllerContRn_Type()
)
cfprApExtpolControllerContRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerContRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerContRn.setDescription("Cisco Firepower extpol:ControllerCont:rn managed object property")
_CfprApExtpolControllerContGenNum_Type = Gauge32
_CfprApExtpolControllerContGenNum_Object = MibTableColumn
cfprApExtpolControllerContGenNum = _CfprApExtpolControllerContGenNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 4, 1, 4),
    _CfprApExtpolControllerContGenNum_Type()
)
cfprApExtpolControllerContGenNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolControllerContGenNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolControllerContGenNum.setDescription("Cisco Firepower extpol:ControllerCont:genNum managed object property")
_CfprApExtpolEpTable_Object = MibTable
cfprApExtpolEpTable = _CfprApExtpolEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5)
)
if mibBuilder.loadTexts:
    cfprApExtpolEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpTable.setDescription("Cisco Firepower extpol:Ep managed object table")
_CfprApExtpolEpEntry_Object = MibTableRow
cfprApExtpolEpEntry = _CfprApExtpolEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1)
)
cfprApExtpolEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpEntry.setDescription("Entry for the cfprApExtpolEpTable table.")
_CfprApExtpolEpInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolEpInstanceId_Object = MibTableColumn
cfprApExtpolEpInstanceId = _CfprApExtpolEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 1),
    _CfprApExtpolEpInstanceId_Type()
)
cfprApExtpolEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolEpDn_Type = CfprApManagedObjectDn
_CfprApExtpolEpDn_Object = MibTableColumn
cfprApExtpolEpDn = _CfprApExtpolEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 2),
    _CfprApExtpolEpDn_Type()
)
cfprApExtpolEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpDn.setDescription("Cisco Firepower extpol:Ep:dn managed object property")
_CfprApExtpolEpRn_Type = SnmpAdminString
_CfprApExtpolEpRn_Object = MibTableColumn
cfprApExtpolEpRn = _CfprApExtpolEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 3),
    _CfprApExtpolEpRn_Type()
)
cfprApExtpolEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpRn.setDescription("Cisco Firepower extpol:Ep:rn managed object property")
_CfprApExtpolEpFsmDescr_Type = SnmpAdminString
_CfprApExtpolEpFsmDescr_Object = MibTableColumn
cfprApExtpolEpFsmDescr = _CfprApExtpolEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 4),
    _CfprApExtpolEpFsmDescr_Type()
)
cfprApExtpolEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmDescr.setDescription("Cisco Firepower extpol:Ep:fsmDescr managed object property")
_CfprApExtpolEpFsmPrev_Type = SnmpAdminString
_CfprApExtpolEpFsmPrev_Object = MibTableColumn
cfprApExtpolEpFsmPrev = _CfprApExtpolEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 5),
    _CfprApExtpolEpFsmPrev_Type()
)
cfprApExtpolEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmPrev.setDescription("Cisco Firepower extpol:Ep:fsmPrev managed object property")
_CfprApExtpolEpFsmProgr_Type = Gauge32
_CfprApExtpolEpFsmProgr_Object = MibTableColumn
cfprApExtpolEpFsmProgr = _CfprApExtpolEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 6),
    _CfprApExtpolEpFsmProgr_Type()
)
cfprApExtpolEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmProgr.setDescription("Cisco Firepower extpol:Ep:fsmProgr managed object property")
_CfprApExtpolEpFsmRmtInvErrCode_Type = Gauge32
_CfprApExtpolEpFsmRmtInvErrCode_Object = MibTableColumn
cfprApExtpolEpFsmRmtInvErrCode = _CfprApExtpolEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 7),
    _CfprApExtpolEpFsmRmtInvErrCode_Type()
)
cfprApExtpolEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtInvErrCode.setDescription("Cisco Firepower extpol:Ep:fsmRmtInvErrCode managed object property")
_CfprApExtpolEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApExtpolEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprApExtpolEpFsmRmtInvErrDescr = _CfprApExtpolEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 8),
    _CfprApExtpolEpFsmRmtInvErrDescr_Type()
)
cfprApExtpolEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtInvErrDescr.setDescription("Cisco Firepower extpol:Ep:fsmRmtInvErrDescr managed object property")
_CfprApExtpolEpFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApExtpolEpFsmRmtInvRslt_Object = MibTableColumn
cfprApExtpolEpFsmRmtInvRslt = _CfprApExtpolEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 9),
    _CfprApExtpolEpFsmRmtInvRslt_Type()
)
cfprApExtpolEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtInvRslt.setDescription("Cisco Firepower extpol:Ep:fsmRmtInvRslt managed object property")
_CfprApExtpolEpFsmStageDescr_Type = SnmpAdminString
_CfprApExtpolEpFsmStageDescr_Object = MibTableColumn
cfprApExtpolEpFsmStageDescr = _CfprApExtpolEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 10),
    _CfprApExtpolEpFsmStageDescr_Type()
)
cfprApExtpolEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageDescr.setDescription("Cisco Firepower extpol:Ep:fsmStageDescr managed object property")
_CfprApExtpolEpFsmStamp_Type = DateAndTime
_CfprApExtpolEpFsmStamp_Object = MibTableColumn
cfprApExtpolEpFsmStamp = _CfprApExtpolEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 11),
    _CfprApExtpolEpFsmStamp_Type()
)
cfprApExtpolEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStamp.setDescription("Cisco Firepower extpol:Ep:fsmStamp managed object property")
_CfprApExtpolEpFsmStatus_Type = SnmpAdminString
_CfprApExtpolEpFsmStatus_Object = MibTableColumn
cfprApExtpolEpFsmStatus = _CfprApExtpolEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 12),
    _CfprApExtpolEpFsmStatus_Type()
)
cfprApExtpolEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStatus.setDescription("Cisco Firepower extpol:Ep:fsmStatus managed object property")
_CfprApExtpolEpFsmTry_Type = Gauge32
_CfprApExtpolEpFsmTry_Object = MibTableColumn
cfprApExtpolEpFsmTry = _CfprApExtpolEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 5, 1, 13),
    _CfprApExtpolEpFsmTry_Type()
)
cfprApExtpolEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTry.setDescription("Cisco Firepower extpol:Ep:fsmTry managed object property")
_CfprApExtpolEpFsmTable_Object = MibTable
cfprApExtpolEpFsmTable = _CfprApExtpolEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6)
)
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTable.setDescription("Cisco Firepower extpol:EpFsm managed object table")
_CfprApExtpolEpFsmEntry_Object = MibTableRow
cfprApExtpolEpFsmEntry = _CfprApExtpolEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1)
)
cfprApExtpolEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmEntry.setDescription("Entry for the cfprApExtpolEpFsmTable table.")
_CfprApExtpolEpFsmInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolEpFsmInstanceId_Object = MibTableColumn
cfprApExtpolEpFsmInstanceId = _CfprApExtpolEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 1),
    _CfprApExtpolEpFsmInstanceId_Type()
)
cfprApExtpolEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolEpFsmDn_Type = CfprApManagedObjectDn
_CfprApExtpolEpFsmDn_Object = MibTableColumn
cfprApExtpolEpFsmDn = _CfprApExtpolEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 2),
    _CfprApExtpolEpFsmDn_Type()
)
cfprApExtpolEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmDn.setDescription("Cisco Firepower extpol:EpFsm:dn managed object property")
_CfprApExtpolEpFsmRn_Type = SnmpAdminString
_CfprApExtpolEpFsmRn_Object = MibTableColumn
cfprApExtpolEpFsmRn = _CfprApExtpolEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 3),
    _CfprApExtpolEpFsmRn_Type()
)
cfprApExtpolEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRn.setDescription("Cisco Firepower extpol:EpFsm:rn managed object property")
_CfprApExtpolEpFsmCompletionTime_Type = DateAndTime
_CfprApExtpolEpFsmCompletionTime_Object = MibTableColumn
cfprApExtpolEpFsmCompletionTime = _CfprApExtpolEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 4),
    _CfprApExtpolEpFsmCompletionTime_Type()
)
cfprApExtpolEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmCompletionTime.setDescription("Cisco Firepower extpol:EpFsm:completionTime managed object property")
_CfprApExtpolEpFsmCurrentFsm_Type = CfprApExtpolEpFsmCurrentFsm
_CfprApExtpolEpFsmCurrentFsm_Object = MibTableColumn
cfprApExtpolEpFsmCurrentFsm = _CfprApExtpolEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 5),
    _CfprApExtpolEpFsmCurrentFsm_Type()
)
cfprApExtpolEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmCurrentFsm.setDescription("Cisco Firepower extpol:EpFsm:currentFsm managed object property")
_CfprApExtpolEpFsmDescrData_Type = SnmpAdminString
_CfprApExtpolEpFsmDescrData_Object = MibTableColumn
cfprApExtpolEpFsmDescrData = _CfprApExtpolEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 6),
    _CfprApExtpolEpFsmDescrData_Type()
)
cfprApExtpolEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmDescrData.setDescription("Cisco Firepower extpol:EpFsm:descr managed object property")
_CfprApExtpolEpFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApExtpolEpFsmFsmStatus_Object = MibTableColumn
cfprApExtpolEpFsmFsmStatus = _CfprApExtpolEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 7),
    _CfprApExtpolEpFsmFsmStatus_Type()
)
cfprApExtpolEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmFsmStatus.setDescription("Cisco Firepower extpol:EpFsm:fsmStatus managed object property")
_CfprApExtpolEpFsmProgress_Type = Gauge32
_CfprApExtpolEpFsmProgress_Object = MibTableColumn
cfprApExtpolEpFsmProgress = _CfprApExtpolEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 8),
    _CfprApExtpolEpFsmProgress_Type()
)
cfprApExtpolEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmProgress.setDescription("Cisco Firepower extpol:EpFsm:progress managed object property")
_CfprApExtpolEpFsmRmtErrCode_Type = Gauge32
_CfprApExtpolEpFsmRmtErrCode_Object = MibTableColumn
cfprApExtpolEpFsmRmtErrCode = _CfprApExtpolEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 9),
    _CfprApExtpolEpFsmRmtErrCode_Type()
)
cfprApExtpolEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtErrCode.setDescription("Cisco Firepower extpol:EpFsm:rmtErrCode managed object property")
_CfprApExtpolEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprApExtpolEpFsmRmtErrDescr_Object = MibTableColumn
cfprApExtpolEpFsmRmtErrDescr = _CfprApExtpolEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 10),
    _CfprApExtpolEpFsmRmtErrDescr_Type()
)
cfprApExtpolEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtErrDescr.setDescription("Cisco Firepower extpol:EpFsm:rmtErrDescr managed object property")
_CfprApExtpolEpFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApExtpolEpFsmRmtRslt_Object = MibTableColumn
cfprApExtpolEpFsmRmtRslt = _CfprApExtpolEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 6, 1, 11),
    _CfprApExtpolEpFsmRmtRslt_Type()
)
cfprApExtpolEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmRmtRslt.setDescription("Cisco Firepower extpol:EpFsm:rmtRslt managed object property")
_CfprApExtpolEpFsmStageTable_Object = MibTable
cfprApExtpolEpFsmStageTable = _CfprApExtpolEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7)
)
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageTable.setDescription("Cisco Firepower extpol:EpFsmStage managed object table")
_CfprApExtpolEpFsmStageEntry_Object = MibTableRow
cfprApExtpolEpFsmStageEntry = _CfprApExtpolEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7, 1)
)
cfprApExtpolEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageEntry.setDescription("Entry for the cfprApExtpolEpFsmStageTable table.")
_CfprApExtpolEpFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolEpFsmStageInstanceId_Object = MibTableColumn
cfprApExtpolEpFsmStageInstanceId = _CfprApExtpolEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7, 1, 1),
    _CfprApExtpolEpFsmStageInstanceId_Type()
)
cfprApExtpolEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolEpFsmStageDn_Type = CfprApManagedObjectDn
_CfprApExtpolEpFsmStageDn_Object = MibTableColumn
cfprApExtpolEpFsmStageDn = _CfprApExtpolEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7, 1, 2),
    _CfprApExtpolEpFsmStageDn_Type()
)
cfprApExtpolEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageDn.setDescription("Cisco Firepower extpol:EpFsmStage:dn managed object property")
_CfprApExtpolEpFsmStageRn_Type = SnmpAdminString
_CfprApExtpolEpFsmStageRn_Object = MibTableColumn
cfprApExtpolEpFsmStageRn = _CfprApExtpolEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7, 1, 3),
    _CfprApExtpolEpFsmStageRn_Type()
)
cfprApExtpolEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageRn.setDescription("Cisco Firepower extpol:EpFsmStage:rn managed object property")
_CfprApExtpolEpFsmStageDescrData_Type = SnmpAdminString
_CfprApExtpolEpFsmStageDescrData_Object = MibTableColumn
cfprApExtpolEpFsmStageDescrData = _CfprApExtpolEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7, 1, 4),
    _CfprApExtpolEpFsmStageDescrData_Type()
)
cfprApExtpolEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageDescrData.setDescription("Cisco Firepower extpol:EpFsmStage:descr managed object property")
_CfprApExtpolEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprApExtpolEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprApExtpolEpFsmStageLastUpdateTime = _CfprApExtpolEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7, 1, 5),
    _CfprApExtpolEpFsmStageLastUpdateTime_Type()
)
cfprApExtpolEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageLastUpdateTime.setDescription("Cisco Firepower extpol:EpFsmStage:lastUpdateTime managed object property")
_CfprApExtpolEpFsmStageName_Type = CfprApExtpolEpFsmStageName
_CfprApExtpolEpFsmStageName_Object = MibTableColumn
cfprApExtpolEpFsmStageName = _CfprApExtpolEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7, 1, 6),
    _CfprApExtpolEpFsmStageName_Type()
)
cfprApExtpolEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageName.setDescription("Cisco Firepower extpol:EpFsmStage:name managed object property")
_CfprApExtpolEpFsmStageOrder_Type = Gauge32
_CfprApExtpolEpFsmStageOrder_Object = MibTableColumn
cfprApExtpolEpFsmStageOrder = _CfprApExtpolEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7, 1, 7),
    _CfprApExtpolEpFsmStageOrder_Type()
)
cfprApExtpolEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageOrder.setDescription("Cisco Firepower extpol:EpFsmStage:order managed object property")
_CfprApExtpolEpFsmStageRetry_Type = Gauge32
_CfprApExtpolEpFsmStageRetry_Object = MibTableColumn
cfprApExtpolEpFsmStageRetry = _CfprApExtpolEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7, 1, 8),
    _CfprApExtpolEpFsmStageRetry_Type()
)
cfprApExtpolEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageRetry.setDescription("Cisco Firepower extpol:EpFsmStage:retry managed object property")
_CfprApExtpolEpFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApExtpolEpFsmStageStageStatus_Object = MibTableColumn
cfprApExtpolEpFsmStageStageStatus = _CfprApExtpolEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 7, 1, 9),
    _CfprApExtpolEpFsmStageStageStatus_Type()
)
cfprApExtpolEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmStageStageStatus.setDescription("Cisco Firepower extpol:EpFsmStage:stageStatus managed object property")
_CfprApExtpolEpFsmTaskTable_Object = MibTable
cfprApExtpolEpFsmTaskTable = _CfprApExtpolEpFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 8)
)
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskTable.setDescription("Cisco Firepower extpol:EpFsmTask managed object table")
_CfprApExtpolEpFsmTaskEntry_Object = MibTableRow
cfprApExtpolEpFsmTaskEntry = _CfprApExtpolEpFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 8, 1)
)
cfprApExtpolEpFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolEpFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskEntry.setDescription("Entry for the cfprApExtpolEpFsmTaskTable table.")
_CfprApExtpolEpFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolEpFsmTaskInstanceId_Object = MibTableColumn
cfprApExtpolEpFsmTaskInstanceId = _CfprApExtpolEpFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 8, 1, 1),
    _CfprApExtpolEpFsmTaskInstanceId_Type()
)
cfprApExtpolEpFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolEpFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApExtpolEpFsmTaskDn_Object = MibTableColumn
cfprApExtpolEpFsmTaskDn = _CfprApExtpolEpFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 8, 1, 2),
    _CfprApExtpolEpFsmTaskDn_Type()
)
cfprApExtpolEpFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskDn.setDescription("Cisco Firepower extpol:EpFsmTask:dn managed object property")
_CfprApExtpolEpFsmTaskRn_Type = SnmpAdminString
_CfprApExtpolEpFsmTaskRn_Object = MibTableColumn
cfprApExtpolEpFsmTaskRn = _CfprApExtpolEpFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 8, 1, 3),
    _CfprApExtpolEpFsmTaskRn_Type()
)
cfprApExtpolEpFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskRn.setDescription("Cisco Firepower extpol:EpFsmTask:rn managed object property")
_CfprApExtpolEpFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApExtpolEpFsmTaskCompletion_Object = MibTableColumn
cfprApExtpolEpFsmTaskCompletion = _CfprApExtpolEpFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 8, 1, 4),
    _CfprApExtpolEpFsmTaskCompletion_Type()
)
cfprApExtpolEpFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskCompletion.setDescription("Cisco Firepower extpol:EpFsmTask:completion managed object property")
_CfprApExtpolEpFsmTaskFlags_Type = CfprApFsmFlags
_CfprApExtpolEpFsmTaskFlags_Object = MibTableColumn
cfprApExtpolEpFsmTaskFlags = _CfprApExtpolEpFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 8, 1, 5),
    _CfprApExtpolEpFsmTaskFlags_Type()
)
cfprApExtpolEpFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskFlags.setDescription("Cisco Firepower extpol:EpFsmTask:flags managed object property")
_CfprApExtpolEpFsmTaskItem_Type = CfprApExtpolEpFsmTaskItem
_CfprApExtpolEpFsmTaskItem_Object = MibTableColumn
cfprApExtpolEpFsmTaskItem = _CfprApExtpolEpFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 8, 1, 6),
    _CfprApExtpolEpFsmTaskItem_Type()
)
cfprApExtpolEpFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskItem.setDescription("Cisco Firepower extpol:EpFsmTask:item managed object property")
_CfprApExtpolEpFsmTaskSeqId_Type = Gauge32
_CfprApExtpolEpFsmTaskSeqId_Object = MibTableColumn
cfprApExtpolEpFsmTaskSeqId = _CfprApExtpolEpFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 8, 1, 7),
    _CfprApExtpolEpFsmTaskSeqId_Type()
)
cfprApExtpolEpFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolEpFsmTaskSeqId.setDescription("Cisco Firepower extpol:EpFsmTask:seqId managed object property")
_CfprApExtpolProviderTable_Object = MibTable
cfprApExtpolProviderTable = _CfprApExtpolProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9)
)
if mibBuilder.loadTexts:
    cfprApExtpolProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderTable.setDescription("Cisco Firepower extpol:Provider managed object table")
_CfprApExtpolProviderEntry_Object = MibTableRow
cfprApExtpolProviderEntry = _CfprApExtpolProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1)
)
cfprApExtpolProviderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolProviderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderEntry.setDescription("Entry for the cfprApExtpolProviderTable table.")
_CfprApExtpolProviderInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolProviderInstanceId_Object = MibTableColumn
cfprApExtpolProviderInstanceId = _CfprApExtpolProviderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 1),
    _CfprApExtpolProviderInstanceId_Type()
)
cfprApExtpolProviderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolProviderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolProviderDn_Type = CfprApManagedObjectDn
_CfprApExtpolProviderDn_Object = MibTableColumn
cfprApExtpolProviderDn = _CfprApExtpolProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 2),
    _CfprApExtpolProviderDn_Type()
)
cfprApExtpolProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderDn.setDescription("Cisco Firepower extpol:Provider:dn managed object property")
_CfprApExtpolProviderRn_Type = SnmpAdminString
_CfprApExtpolProviderRn_Object = MibTableColumn
cfprApExtpolProviderRn = _CfprApExtpolProviderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 3),
    _CfprApExtpolProviderRn_Type()
)
cfprApExtpolProviderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderRn.setDescription("Cisco Firepower extpol:Provider:rn managed object property")
_CfprApExtpolProviderCapability_Type = CfprApExtpolAppCapability
_CfprApExtpolProviderCapability_Object = MibTableColumn
cfprApExtpolProviderCapability = _CfprApExtpolProviderCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 4),
    _CfprApExtpolProviderCapability_Type()
)
cfprApExtpolProviderCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderCapability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderCapability.setDescription("Cisco Firepower extpol:Provider:capability managed object property")
_CfprApExtpolProviderConnProtocol_Type = CfprApExtpolConnProtocol
_CfprApExtpolProviderConnProtocol_Object = MibTableColumn
cfprApExtpolProviderConnProtocol = _CfprApExtpolProviderConnProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 5),
    _CfprApExtpolProviderConnProtocol_Type()
)
cfprApExtpolProviderConnProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderConnProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderConnProtocol.setDescription("Cisco Firepower extpol:Provider:connProtocol managed object property")
_CfprApExtpolProviderFsmDescr_Type = SnmpAdminString
_CfprApExtpolProviderFsmDescr_Object = MibTableColumn
cfprApExtpolProviderFsmDescr = _CfprApExtpolProviderFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 6),
    _CfprApExtpolProviderFsmDescr_Type()
)
cfprApExtpolProviderFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmDescr.setDescription("Cisco Firepower extpol:Provider:fsmDescr managed object property")
_CfprApExtpolProviderFsmPrev_Type = SnmpAdminString
_CfprApExtpolProviderFsmPrev_Object = MibTableColumn
cfprApExtpolProviderFsmPrev = _CfprApExtpolProviderFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 7),
    _CfprApExtpolProviderFsmPrev_Type()
)
cfprApExtpolProviderFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmPrev.setDescription("Cisco Firepower extpol:Provider:fsmPrev managed object property")
_CfprApExtpolProviderFsmProgr_Type = Gauge32
_CfprApExtpolProviderFsmProgr_Object = MibTableColumn
cfprApExtpolProviderFsmProgr = _CfprApExtpolProviderFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 8),
    _CfprApExtpolProviderFsmProgr_Type()
)
cfprApExtpolProviderFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmProgr.setDescription("Cisco Firepower extpol:Provider:fsmProgr managed object property")
_CfprApExtpolProviderFsmRmtInvErrCode_Type = Gauge32
_CfprApExtpolProviderFsmRmtInvErrCode_Object = MibTableColumn
cfprApExtpolProviderFsmRmtInvErrCode = _CfprApExtpolProviderFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 9),
    _CfprApExtpolProviderFsmRmtInvErrCode_Type()
)
cfprApExtpolProviderFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtInvErrCode.setDescription("Cisco Firepower extpol:Provider:fsmRmtInvErrCode managed object property")
_CfprApExtpolProviderFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApExtpolProviderFsmRmtInvErrDescr_Object = MibTableColumn
cfprApExtpolProviderFsmRmtInvErrDescr = _CfprApExtpolProviderFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 10),
    _CfprApExtpolProviderFsmRmtInvErrDescr_Type()
)
cfprApExtpolProviderFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtInvErrDescr.setDescription("Cisco Firepower extpol:Provider:fsmRmtInvErrDescr managed object property")
_CfprApExtpolProviderFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApExtpolProviderFsmRmtInvRslt_Object = MibTableColumn
cfprApExtpolProviderFsmRmtInvRslt = _CfprApExtpolProviderFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 11),
    _CfprApExtpolProviderFsmRmtInvRslt_Type()
)
cfprApExtpolProviderFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtInvRslt.setDescription("Cisco Firepower extpol:Provider:fsmRmtInvRslt managed object property")
_CfprApExtpolProviderFsmStageDescr_Type = SnmpAdminString
_CfprApExtpolProviderFsmStageDescr_Object = MibTableColumn
cfprApExtpolProviderFsmStageDescr = _CfprApExtpolProviderFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 12),
    _CfprApExtpolProviderFsmStageDescr_Type()
)
cfprApExtpolProviderFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageDescr.setDescription("Cisco Firepower extpol:Provider:fsmStageDescr managed object property")
_CfprApExtpolProviderFsmStamp_Type = DateAndTime
_CfprApExtpolProviderFsmStamp_Object = MibTableColumn
cfprApExtpolProviderFsmStamp = _CfprApExtpolProviderFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 13),
    _CfprApExtpolProviderFsmStamp_Type()
)
cfprApExtpolProviderFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStamp.setDescription("Cisco Firepower extpol:Provider:fsmStamp managed object property")
_CfprApExtpolProviderFsmStatus_Type = SnmpAdminString
_CfprApExtpolProviderFsmStatus_Object = MibTableColumn
cfprApExtpolProviderFsmStatus = _CfprApExtpolProviderFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 14),
    _CfprApExtpolProviderFsmStatus_Type()
)
cfprApExtpolProviderFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStatus.setDescription("Cisco Firepower extpol:Provider:fsmStatus managed object property")
_CfprApExtpolProviderFsmTry_Type = Gauge32
_CfprApExtpolProviderFsmTry_Object = MibTableColumn
cfprApExtpolProviderFsmTry = _CfprApExtpolProviderFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 15),
    _CfprApExtpolProviderFsmTry_Type()
)
cfprApExtpolProviderFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTry.setDescription("Cisco Firepower extpol:Provider:fsmTry managed object property")
_CfprApExtpolProviderHost_Type = SnmpAdminString
_CfprApExtpolProviderHost_Object = MibTableColumn
cfprApExtpolProviderHost = _CfprApExtpolProviderHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 16),
    _CfprApExtpolProviderHost_Type()
)
cfprApExtpolProviderHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderHost.setDescription("Cisco Firepower extpol:Provider:host managed object property")
_CfprApExtpolProviderId_Type = Gauge32
_CfprApExtpolProviderId_Object = MibTableColumn
cfprApExtpolProviderId = _CfprApExtpolProviderId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 17),
    _CfprApExtpolProviderId_Type()
)
cfprApExtpolProviderId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderId.setDescription("Cisco Firepower extpol:Provider:id managed object property")
_CfprApExtpolProviderInterest_Type = CfprApExtpolAppCapability
_CfprApExtpolProviderInterest_Object = MibTableColumn
cfprApExtpolProviderInterest = _CfprApExtpolProviderInterest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 18),
    _CfprApExtpolProviderInterest_Type()
)
cfprApExtpolProviderInterest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderInterest.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderInterest.setDescription("Cisco Firepower extpol:Provider:interest managed object property")
_CfprApExtpolProviderIp_Type = InetAddressIPv4
_CfprApExtpolProviderIp_Object = MibTableColumn
cfprApExtpolProviderIp = _CfprApExtpolProviderIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 19),
    _CfprApExtpolProviderIp_Type()
)
cfprApExtpolProviderIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderIp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderIp.setDescription("Cisco Firepower extpol:Provider:ip managed object property")
_CfprApExtpolProviderIpv6_Type = InetAddressIPv6
_CfprApExtpolProviderIpv6_Object = MibTableColumn
cfprApExtpolProviderIpv6 = _CfprApExtpolProviderIpv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 20),
    _CfprApExtpolProviderIpv6_Type()
)
cfprApExtpolProviderIpv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderIpv6.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderIpv6.setDescription("Cisco Firepower extpol:Provider:ipv6 managed object property")
_CfprApExtpolProviderLastPollTs_Type = DateAndTime
_CfprApExtpolProviderLastPollTs_Object = MibTableColumn
cfprApExtpolProviderLastPollTs = _CfprApExtpolProviderLastPollTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 21),
    _CfprApExtpolProviderLastPollTs_Type()
)
cfprApExtpolProviderLastPollTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderLastPollTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderLastPollTs.setDescription("Cisco Firepower extpol:Provider:lastPollTs managed object property")
_CfprApExtpolProviderName_Type = SnmpAdminString
_CfprApExtpolProviderName_Object = MibTableColumn
cfprApExtpolProviderName = _CfprApExtpolProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 22),
    _CfprApExtpolProviderName_Type()
)
cfprApExtpolProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderName.setDescription("Cisco Firepower extpol:Provider:name managed object property")
_CfprApExtpolProviderOperState_Type = CfprApExtpolConnectorOperState
_CfprApExtpolProviderOperState_Object = MibTableColumn
cfprApExtpolProviderOperState = _CfprApExtpolProviderOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 23),
    _CfprApExtpolProviderOperState_Type()
)
cfprApExtpolProviderOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderOperState.setDescription("Cisco Firepower extpol:Provider:operState managed object property")
_CfprApExtpolProviderType_Type = CfprApExtpolConnType
_CfprApExtpolProviderType_Object = MibTableColumn
cfprApExtpolProviderType = _CfprApExtpolProviderType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 24),
    _CfprApExtpolProviderType_Type()
)
cfprApExtpolProviderType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderType.setDescription("Cisco Firepower extpol:Provider:type managed object property")
_CfprApExtpolProviderVersion_Type = SnmpAdminString
_CfprApExtpolProviderVersion_Object = MibTableColumn
cfprApExtpolProviderVersion = _CfprApExtpolProviderVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 9, 1, 25),
    _CfprApExtpolProviderVersion_Type()
)
cfprApExtpolProviderVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderVersion.setDescription("Cisco Firepower extpol:Provider:version managed object property")
_CfprApExtpolProviderContTable_Object = MibTable
cfprApExtpolProviderContTable = _CfprApExtpolProviderContTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 10)
)
if mibBuilder.loadTexts:
    cfprApExtpolProviderContTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderContTable.setDescription("Cisco Firepower extpol:ProviderCont managed object table")
_CfprApExtpolProviderContEntry_Object = MibTableRow
cfprApExtpolProviderContEntry = _CfprApExtpolProviderContEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 10, 1)
)
cfprApExtpolProviderContEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolProviderContInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolProviderContEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderContEntry.setDescription("Entry for the cfprApExtpolProviderContTable table.")
_CfprApExtpolProviderContInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolProviderContInstanceId_Object = MibTableColumn
cfprApExtpolProviderContInstanceId = _CfprApExtpolProviderContInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 10, 1, 1),
    _CfprApExtpolProviderContInstanceId_Type()
)
cfprApExtpolProviderContInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolProviderContInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderContInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolProviderContDn_Type = CfprApManagedObjectDn
_CfprApExtpolProviderContDn_Object = MibTableColumn
cfprApExtpolProviderContDn = _CfprApExtpolProviderContDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 10, 1, 2),
    _CfprApExtpolProviderContDn_Type()
)
cfprApExtpolProviderContDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderContDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderContDn.setDescription("Cisco Firepower extpol:ProviderCont:dn managed object property")
_CfprApExtpolProviderContRn_Type = SnmpAdminString
_CfprApExtpolProviderContRn_Object = MibTableColumn
cfprApExtpolProviderContRn = _CfprApExtpolProviderContRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 10, 1, 3),
    _CfprApExtpolProviderContRn_Type()
)
cfprApExtpolProviderContRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderContRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderContRn.setDescription("Cisco Firepower extpol:ProviderCont:rn managed object property")
_CfprApExtpolProviderContGenNum_Type = Gauge32
_CfprApExtpolProviderContGenNum_Object = MibTableColumn
cfprApExtpolProviderContGenNum = _CfprApExtpolProviderContGenNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 10, 1, 4),
    _CfprApExtpolProviderContGenNum_Type()
)
cfprApExtpolProviderContGenNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderContGenNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderContGenNum.setDescription("Cisco Firepower extpol:ProviderCont:genNum managed object property")
_CfprApExtpolProviderFsmTable_Object = MibTable
cfprApExtpolProviderFsmTable = _CfprApExtpolProviderFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11)
)
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTable.setDescription("Cisco Firepower extpol:ProviderFsm managed object table")
_CfprApExtpolProviderFsmEntry_Object = MibTableRow
cfprApExtpolProviderFsmEntry = _CfprApExtpolProviderFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1)
)
cfprApExtpolProviderFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolProviderFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmEntry.setDescription("Entry for the cfprApExtpolProviderFsmTable table.")
_CfprApExtpolProviderFsmInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolProviderFsmInstanceId_Object = MibTableColumn
cfprApExtpolProviderFsmInstanceId = _CfprApExtpolProviderFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 1),
    _CfprApExtpolProviderFsmInstanceId_Type()
)
cfprApExtpolProviderFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolProviderFsmDn_Type = CfprApManagedObjectDn
_CfprApExtpolProviderFsmDn_Object = MibTableColumn
cfprApExtpolProviderFsmDn = _CfprApExtpolProviderFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 2),
    _CfprApExtpolProviderFsmDn_Type()
)
cfprApExtpolProviderFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmDn.setDescription("Cisco Firepower extpol:ProviderFsm:dn managed object property")
_CfprApExtpolProviderFsmRn_Type = SnmpAdminString
_CfprApExtpolProviderFsmRn_Object = MibTableColumn
cfprApExtpolProviderFsmRn = _CfprApExtpolProviderFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 3),
    _CfprApExtpolProviderFsmRn_Type()
)
cfprApExtpolProviderFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRn.setDescription("Cisco Firepower extpol:ProviderFsm:rn managed object property")
_CfprApExtpolProviderFsmCompletionTime_Type = DateAndTime
_CfprApExtpolProviderFsmCompletionTime_Object = MibTableColumn
cfprApExtpolProviderFsmCompletionTime = _CfprApExtpolProviderFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 4),
    _CfprApExtpolProviderFsmCompletionTime_Type()
)
cfprApExtpolProviderFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmCompletionTime.setDescription("Cisco Firepower extpol:ProviderFsm:completionTime managed object property")
_CfprApExtpolProviderFsmCurrentFsm_Type = CfprApExtpolProviderFsmCurrentFsm
_CfprApExtpolProviderFsmCurrentFsm_Object = MibTableColumn
cfprApExtpolProviderFsmCurrentFsm = _CfprApExtpolProviderFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 5),
    _CfprApExtpolProviderFsmCurrentFsm_Type()
)
cfprApExtpolProviderFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmCurrentFsm.setDescription("Cisco Firepower extpol:ProviderFsm:currentFsm managed object property")
_CfprApExtpolProviderFsmDescrData_Type = SnmpAdminString
_CfprApExtpolProviderFsmDescrData_Object = MibTableColumn
cfprApExtpolProviderFsmDescrData = _CfprApExtpolProviderFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 6),
    _CfprApExtpolProviderFsmDescrData_Type()
)
cfprApExtpolProviderFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmDescrData.setDescription("Cisco Firepower extpol:ProviderFsm:descr managed object property")
_CfprApExtpolProviderFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApExtpolProviderFsmFsmStatus_Object = MibTableColumn
cfprApExtpolProviderFsmFsmStatus = _CfprApExtpolProviderFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 7),
    _CfprApExtpolProviderFsmFsmStatus_Type()
)
cfprApExtpolProviderFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmFsmStatus.setDescription("Cisco Firepower extpol:ProviderFsm:fsmStatus managed object property")
_CfprApExtpolProviderFsmProgress_Type = Gauge32
_CfprApExtpolProviderFsmProgress_Object = MibTableColumn
cfprApExtpolProviderFsmProgress = _CfprApExtpolProviderFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 8),
    _CfprApExtpolProviderFsmProgress_Type()
)
cfprApExtpolProviderFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmProgress.setDescription("Cisco Firepower extpol:ProviderFsm:progress managed object property")
_CfprApExtpolProviderFsmRmtErrCode_Type = Gauge32
_CfprApExtpolProviderFsmRmtErrCode_Object = MibTableColumn
cfprApExtpolProviderFsmRmtErrCode = _CfprApExtpolProviderFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 9),
    _CfprApExtpolProviderFsmRmtErrCode_Type()
)
cfprApExtpolProviderFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtErrCode.setDescription("Cisco Firepower extpol:ProviderFsm:rmtErrCode managed object property")
_CfprApExtpolProviderFsmRmtErrDescr_Type = SnmpAdminString
_CfprApExtpolProviderFsmRmtErrDescr_Object = MibTableColumn
cfprApExtpolProviderFsmRmtErrDescr = _CfprApExtpolProviderFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 10),
    _CfprApExtpolProviderFsmRmtErrDescr_Type()
)
cfprApExtpolProviderFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtErrDescr.setDescription("Cisco Firepower extpol:ProviderFsm:rmtErrDescr managed object property")
_CfprApExtpolProviderFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApExtpolProviderFsmRmtRslt_Object = MibTableColumn
cfprApExtpolProviderFsmRmtRslt = _CfprApExtpolProviderFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 11, 1, 11),
    _CfprApExtpolProviderFsmRmtRslt_Type()
)
cfprApExtpolProviderFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmRmtRslt.setDescription("Cisco Firepower extpol:ProviderFsm:rmtRslt managed object property")
_CfprApExtpolProviderFsmStageTable_Object = MibTable
cfprApExtpolProviderFsmStageTable = _CfprApExtpolProviderFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12)
)
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageTable.setDescription("Cisco Firepower extpol:ProviderFsmStage managed object table")
_CfprApExtpolProviderFsmStageEntry_Object = MibTableRow
cfprApExtpolProviderFsmStageEntry = _CfprApExtpolProviderFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12, 1)
)
cfprApExtpolProviderFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolProviderFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageEntry.setDescription("Entry for the cfprApExtpolProviderFsmStageTable table.")
_CfprApExtpolProviderFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolProviderFsmStageInstanceId_Object = MibTableColumn
cfprApExtpolProviderFsmStageInstanceId = _CfprApExtpolProviderFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12, 1, 1),
    _CfprApExtpolProviderFsmStageInstanceId_Type()
)
cfprApExtpolProviderFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolProviderFsmStageDn_Type = CfprApManagedObjectDn
_CfprApExtpolProviderFsmStageDn_Object = MibTableColumn
cfprApExtpolProviderFsmStageDn = _CfprApExtpolProviderFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12, 1, 2),
    _CfprApExtpolProviderFsmStageDn_Type()
)
cfprApExtpolProviderFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageDn.setDescription("Cisco Firepower extpol:ProviderFsmStage:dn managed object property")
_CfprApExtpolProviderFsmStageRn_Type = SnmpAdminString
_CfprApExtpolProviderFsmStageRn_Object = MibTableColumn
cfprApExtpolProviderFsmStageRn = _CfprApExtpolProviderFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12, 1, 3),
    _CfprApExtpolProviderFsmStageRn_Type()
)
cfprApExtpolProviderFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageRn.setDescription("Cisco Firepower extpol:ProviderFsmStage:rn managed object property")
_CfprApExtpolProviderFsmStageDescrData_Type = SnmpAdminString
_CfprApExtpolProviderFsmStageDescrData_Object = MibTableColumn
cfprApExtpolProviderFsmStageDescrData = _CfprApExtpolProviderFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12, 1, 4),
    _CfprApExtpolProviderFsmStageDescrData_Type()
)
cfprApExtpolProviderFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageDescrData.setDescription("Cisco Firepower extpol:ProviderFsmStage:descr managed object property")
_CfprApExtpolProviderFsmStageLastUpdateTime_Type = DateAndTime
_CfprApExtpolProviderFsmStageLastUpdateTime_Object = MibTableColumn
cfprApExtpolProviderFsmStageLastUpdateTime = _CfprApExtpolProviderFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12, 1, 5),
    _CfprApExtpolProviderFsmStageLastUpdateTime_Type()
)
cfprApExtpolProviderFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageLastUpdateTime.setDescription("Cisco Firepower extpol:ProviderFsmStage:lastUpdateTime managed object property")
_CfprApExtpolProviderFsmStageName_Type = CfprApExtpolProviderFsmStageName
_CfprApExtpolProviderFsmStageName_Object = MibTableColumn
cfprApExtpolProviderFsmStageName = _CfprApExtpolProviderFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12, 1, 6),
    _CfprApExtpolProviderFsmStageName_Type()
)
cfprApExtpolProviderFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageName.setDescription("Cisco Firepower extpol:ProviderFsmStage:name managed object property")
_CfprApExtpolProviderFsmStageOrder_Type = Gauge32
_CfprApExtpolProviderFsmStageOrder_Object = MibTableColumn
cfprApExtpolProviderFsmStageOrder = _CfprApExtpolProviderFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12, 1, 7),
    _CfprApExtpolProviderFsmStageOrder_Type()
)
cfprApExtpolProviderFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageOrder.setDescription("Cisco Firepower extpol:ProviderFsmStage:order managed object property")
_CfprApExtpolProviderFsmStageRetry_Type = Gauge32
_CfprApExtpolProviderFsmStageRetry_Object = MibTableColumn
cfprApExtpolProviderFsmStageRetry = _CfprApExtpolProviderFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12, 1, 8),
    _CfprApExtpolProviderFsmStageRetry_Type()
)
cfprApExtpolProviderFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageRetry.setDescription("Cisco Firepower extpol:ProviderFsmStage:retry managed object property")
_CfprApExtpolProviderFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApExtpolProviderFsmStageStageStatus_Object = MibTableColumn
cfprApExtpolProviderFsmStageStageStatus = _CfprApExtpolProviderFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 12, 1, 9),
    _CfprApExtpolProviderFsmStageStageStatus_Type()
)
cfprApExtpolProviderFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmStageStageStatus.setDescription("Cisco Firepower extpol:ProviderFsmStage:stageStatus managed object property")
_CfprApExtpolProviderFsmTaskTable_Object = MibTable
cfprApExtpolProviderFsmTaskTable = _CfprApExtpolProviderFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 13)
)
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskTable.setDescription("Cisco Firepower extpol:ProviderFsmTask managed object table")
_CfprApExtpolProviderFsmTaskEntry_Object = MibTableRow
cfprApExtpolProviderFsmTaskEntry = _CfprApExtpolProviderFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 13, 1)
)
cfprApExtpolProviderFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolProviderFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskEntry.setDescription("Entry for the cfprApExtpolProviderFsmTaskTable table.")
_CfprApExtpolProviderFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolProviderFsmTaskInstanceId_Object = MibTableColumn
cfprApExtpolProviderFsmTaskInstanceId = _CfprApExtpolProviderFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 13, 1, 1),
    _CfprApExtpolProviderFsmTaskInstanceId_Type()
)
cfprApExtpolProviderFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolProviderFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApExtpolProviderFsmTaskDn_Object = MibTableColumn
cfprApExtpolProviderFsmTaskDn = _CfprApExtpolProviderFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 13, 1, 2),
    _CfprApExtpolProviderFsmTaskDn_Type()
)
cfprApExtpolProviderFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskDn.setDescription("Cisco Firepower extpol:ProviderFsmTask:dn managed object property")
_CfprApExtpolProviderFsmTaskRn_Type = SnmpAdminString
_CfprApExtpolProviderFsmTaskRn_Object = MibTableColumn
cfprApExtpolProviderFsmTaskRn = _CfprApExtpolProviderFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 13, 1, 3),
    _CfprApExtpolProviderFsmTaskRn_Type()
)
cfprApExtpolProviderFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskRn.setDescription("Cisco Firepower extpol:ProviderFsmTask:rn managed object property")
_CfprApExtpolProviderFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApExtpolProviderFsmTaskCompletion_Object = MibTableColumn
cfprApExtpolProviderFsmTaskCompletion = _CfprApExtpolProviderFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 13, 1, 4),
    _CfprApExtpolProviderFsmTaskCompletion_Type()
)
cfprApExtpolProviderFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskCompletion.setDescription("Cisco Firepower extpol:ProviderFsmTask:completion managed object property")
_CfprApExtpolProviderFsmTaskFlags_Type = CfprApFsmFlags
_CfprApExtpolProviderFsmTaskFlags_Object = MibTableColumn
cfprApExtpolProviderFsmTaskFlags = _CfprApExtpolProviderFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 13, 1, 5),
    _CfprApExtpolProviderFsmTaskFlags_Type()
)
cfprApExtpolProviderFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskFlags.setDescription("Cisco Firepower extpol:ProviderFsmTask:flags managed object property")
_CfprApExtpolProviderFsmTaskItem_Type = CfprApExtpolProviderFsmTaskItem
_CfprApExtpolProviderFsmTaskItem_Object = MibTableColumn
cfprApExtpolProviderFsmTaskItem = _CfprApExtpolProviderFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 13, 1, 6),
    _CfprApExtpolProviderFsmTaskItem_Type()
)
cfprApExtpolProviderFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskItem.setDescription("Cisco Firepower extpol:ProviderFsmTask:item managed object property")
_CfprApExtpolProviderFsmTaskSeqId_Type = Gauge32
_CfprApExtpolProviderFsmTaskSeqId_Object = MibTableColumn
cfprApExtpolProviderFsmTaskSeqId = _CfprApExtpolProviderFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 13, 1, 7),
    _CfprApExtpolProviderFsmTaskSeqId_Type()
)
cfprApExtpolProviderFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolProviderFsmTaskSeqId.setDescription("Cisco Firepower extpol:ProviderFsmTask:seqId managed object property")
_CfprApExtpolRegistryTable_Object = MibTable
cfprApExtpolRegistryTable = _CfprApExtpolRegistryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14)
)
if mibBuilder.loadTexts:
    cfprApExtpolRegistryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryTable.setDescription("Cisco Firepower extpol:Registry managed object table")
_CfprApExtpolRegistryEntry_Object = MibTableRow
cfprApExtpolRegistryEntry = _CfprApExtpolRegistryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1)
)
cfprApExtpolRegistryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolRegistryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolRegistryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryEntry.setDescription("Entry for the cfprApExtpolRegistryTable table.")
_CfprApExtpolRegistryInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolRegistryInstanceId_Object = MibTableColumn
cfprApExtpolRegistryInstanceId = _CfprApExtpolRegistryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 1),
    _CfprApExtpolRegistryInstanceId_Type()
)
cfprApExtpolRegistryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolRegistryDn_Type = CfprApManagedObjectDn
_CfprApExtpolRegistryDn_Object = MibTableColumn
cfprApExtpolRegistryDn = _CfprApExtpolRegistryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 2),
    _CfprApExtpolRegistryDn_Type()
)
cfprApExtpolRegistryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryDn.setDescription("Cisco Firepower extpol:Registry:dn managed object property")
_CfprApExtpolRegistryRn_Type = SnmpAdminString
_CfprApExtpolRegistryRn_Object = MibTableColumn
cfprApExtpolRegistryRn = _CfprApExtpolRegistryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 3),
    _CfprApExtpolRegistryRn_Type()
)
cfprApExtpolRegistryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryRn.setDescription("Cisco Firepower extpol:Registry:rn managed object property")
_CfprApExtpolRegistryCapability_Type = CfprApExtpolAppCapability
_CfprApExtpolRegistryCapability_Object = MibTableColumn
cfprApExtpolRegistryCapability = _CfprApExtpolRegistryCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 4),
    _CfprApExtpolRegistryCapability_Type()
)
cfprApExtpolRegistryCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryCapability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryCapability.setDescription("Cisco Firepower extpol:Registry:capability managed object property")
_CfprApExtpolRegistryConnProtocol_Type = CfprApExtpolConnProtocol
_CfprApExtpolRegistryConnProtocol_Object = MibTableColumn
cfprApExtpolRegistryConnProtocol = _CfprApExtpolRegistryConnProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 5),
    _CfprApExtpolRegistryConnProtocol_Type()
)
cfprApExtpolRegistryConnProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryConnProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryConnProtocol.setDescription("Cisco Firepower extpol:Registry:connProtocol managed object property")
_CfprApExtpolRegistryFsmDescr_Type = SnmpAdminString
_CfprApExtpolRegistryFsmDescr_Object = MibTableColumn
cfprApExtpolRegistryFsmDescr = _CfprApExtpolRegistryFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 6),
    _CfprApExtpolRegistryFsmDescr_Type()
)
cfprApExtpolRegistryFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmDescr.setDescription("Cisco Firepower extpol:Registry:fsmDescr managed object property")
_CfprApExtpolRegistryFsmPrev_Type = SnmpAdminString
_CfprApExtpolRegistryFsmPrev_Object = MibTableColumn
cfprApExtpolRegistryFsmPrev = _CfprApExtpolRegistryFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 7),
    _CfprApExtpolRegistryFsmPrev_Type()
)
cfprApExtpolRegistryFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmPrev.setDescription("Cisco Firepower extpol:Registry:fsmPrev managed object property")
_CfprApExtpolRegistryFsmProgr_Type = Gauge32
_CfprApExtpolRegistryFsmProgr_Object = MibTableColumn
cfprApExtpolRegistryFsmProgr = _CfprApExtpolRegistryFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 8),
    _CfprApExtpolRegistryFsmProgr_Type()
)
cfprApExtpolRegistryFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmProgr.setDescription("Cisco Firepower extpol:Registry:fsmProgr managed object property")
_CfprApExtpolRegistryFsmRmtInvErrCode_Type = Gauge32
_CfprApExtpolRegistryFsmRmtInvErrCode_Object = MibTableColumn
cfprApExtpolRegistryFsmRmtInvErrCode = _CfprApExtpolRegistryFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 9),
    _CfprApExtpolRegistryFsmRmtInvErrCode_Type()
)
cfprApExtpolRegistryFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtInvErrCode.setDescription("Cisco Firepower extpol:Registry:fsmRmtInvErrCode managed object property")
_CfprApExtpolRegistryFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApExtpolRegistryFsmRmtInvErrDescr_Object = MibTableColumn
cfprApExtpolRegistryFsmRmtInvErrDescr = _CfprApExtpolRegistryFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 10),
    _CfprApExtpolRegistryFsmRmtInvErrDescr_Type()
)
cfprApExtpolRegistryFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtInvErrDescr.setDescription("Cisco Firepower extpol:Registry:fsmRmtInvErrDescr managed object property")
_CfprApExtpolRegistryFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApExtpolRegistryFsmRmtInvRslt_Object = MibTableColumn
cfprApExtpolRegistryFsmRmtInvRslt = _CfprApExtpolRegistryFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 11),
    _CfprApExtpolRegistryFsmRmtInvRslt_Type()
)
cfprApExtpolRegistryFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtInvRslt.setDescription("Cisco Firepower extpol:Registry:fsmRmtInvRslt managed object property")
_CfprApExtpolRegistryFsmStageDescr_Type = SnmpAdminString
_CfprApExtpolRegistryFsmStageDescr_Object = MibTableColumn
cfprApExtpolRegistryFsmStageDescr = _CfprApExtpolRegistryFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 12),
    _CfprApExtpolRegistryFsmStageDescr_Type()
)
cfprApExtpolRegistryFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageDescr.setDescription("Cisco Firepower extpol:Registry:fsmStageDescr managed object property")
_CfprApExtpolRegistryFsmStamp_Type = DateAndTime
_CfprApExtpolRegistryFsmStamp_Object = MibTableColumn
cfprApExtpolRegistryFsmStamp = _CfprApExtpolRegistryFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 13),
    _CfprApExtpolRegistryFsmStamp_Type()
)
cfprApExtpolRegistryFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStamp.setDescription("Cisco Firepower extpol:Registry:fsmStamp managed object property")
_CfprApExtpolRegistryFsmStatus_Type = SnmpAdminString
_CfprApExtpolRegistryFsmStatus_Object = MibTableColumn
cfprApExtpolRegistryFsmStatus = _CfprApExtpolRegistryFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 14),
    _CfprApExtpolRegistryFsmStatus_Type()
)
cfprApExtpolRegistryFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStatus.setDescription("Cisco Firepower extpol:Registry:fsmStatus managed object property")
_CfprApExtpolRegistryFsmTry_Type = Gauge32
_CfprApExtpolRegistryFsmTry_Object = MibTableColumn
cfprApExtpolRegistryFsmTry = _CfprApExtpolRegistryFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 15),
    _CfprApExtpolRegistryFsmTry_Type()
)
cfprApExtpolRegistryFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTry.setDescription("Cisco Firepower extpol:Registry:fsmTry managed object property")
_CfprApExtpolRegistryGenNum_Type = Gauge32
_CfprApExtpolRegistryGenNum_Object = MibTableColumn
cfprApExtpolRegistryGenNum = _CfprApExtpolRegistryGenNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 16),
    _CfprApExtpolRegistryGenNum_Type()
)
cfprApExtpolRegistryGenNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryGenNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryGenNum.setDescription("Cisco Firepower extpol:Registry:genNum managed object property")
_CfprApExtpolRegistryGuid_Type = SnmpAdminString
_CfprApExtpolRegistryGuid_Object = MibTableColumn
cfprApExtpolRegistryGuid = _CfprApExtpolRegistryGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 17),
    _CfprApExtpolRegistryGuid_Type()
)
cfprApExtpolRegistryGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryGuid.setDescription("Cisco Firepower extpol:Registry:guid managed object property")
_CfprApExtpolRegistryHost_Type = SnmpAdminString
_CfprApExtpolRegistryHost_Object = MibTableColumn
cfprApExtpolRegistryHost = _CfprApExtpolRegistryHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 18),
    _CfprApExtpolRegistryHost_Type()
)
cfprApExtpolRegistryHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryHost.setDescription("Cisco Firepower extpol:Registry:host managed object property")
_CfprApExtpolRegistryId_Type = Gauge32
_CfprApExtpolRegistryId_Object = MibTableColumn
cfprApExtpolRegistryId = _CfprApExtpolRegistryId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 19),
    _CfprApExtpolRegistryId_Type()
)
cfprApExtpolRegistryId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryId.setDescription("Cisco Firepower extpol:Registry:id managed object property")
_CfprApExtpolRegistryIdCount_Type = Gauge32
_CfprApExtpolRegistryIdCount_Object = MibTableColumn
cfprApExtpolRegistryIdCount = _CfprApExtpolRegistryIdCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 20),
    _CfprApExtpolRegistryIdCount_Type()
)
cfprApExtpolRegistryIdCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryIdCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryIdCount.setDescription("Cisco Firepower extpol:Registry:idCount managed object property")
_CfprApExtpolRegistryInterest_Type = CfprApExtpolAppCapability
_CfprApExtpolRegistryInterest_Object = MibTableColumn
cfprApExtpolRegistryInterest = _CfprApExtpolRegistryInterest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 21),
    _CfprApExtpolRegistryInterest_Type()
)
cfprApExtpolRegistryInterest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryInterest.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryInterest.setDescription("Cisco Firepower extpol:Registry:interest managed object property")
_CfprApExtpolRegistryIp_Type = InetAddressIPv4
_CfprApExtpolRegistryIp_Object = MibTableColumn
cfprApExtpolRegistryIp = _CfprApExtpolRegistryIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 22),
    _CfprApExtpolRegistryIp_Type()
)
cfprApExtpolRegistryIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryIp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryIp.setDescription("Cisco Firepower extpol:Registry:ip managed object property")
_CfprApExtpolRegistryIpv6_Type = InetAddressIPv6
_CfprApExtpolRegistryIpv6_Object = MibTableColumn
cfprApExtpolRegistryIpv6 = _CfprApExtpolRegistryIpv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 23),
    _CfprApExtpolRegistryIpv6_Type()
)
cfprApExtpolRegistryIpv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryIpv6.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryIpv6.setDescription("Cisco Firepower extpol:Registry:ipv6 managed object property")
_CfprApExtpolRegistryLastPollTs_Type = DateAndTime
_CfprApExtpolRegistryLastPollTs_Object = MibTableColumn
cfprApExtpolRegistryLastPollTs = _CfprApExtpolRegistryLastPollTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 24),
    _CfprApExtpolRegistryLastPollTs_Type()
)
cfprApExtpolRegistryLastPollTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryLastPollTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryLastPollTs.setDescription("Cisco Firepower extpol:Registry:lastPollTs managed object property")
_CfprApExtpolRegistryName_Type = SnmpAdminString
_CfprApExtpolRegistryName_Object = MibTableColumn
cfprApExtpolRegistryName = _CfprApExtpolRegistryName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 25),
    _CfprApExtpolRegistryName_Type()
)
cfprApExtpolRegistryName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryName.setDescription("Cisco Firepower extpol:Registry:name managed object property")
_CfprApExtpolRegistryOperState_Type = CfprApExtpolConnectorOperState
_CfprApExtpolRegistryOperState_Object = MibTableColumn
cfprApExtpolRegistryOperState = _CfprApExtpolRegistryOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 26),
    _CfprApExtpolRegistryOperState_Type()
)
cfprApExtpolRegistryOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryOperState.setDescription("Cisco Firepower extpol:Registry:operState managed object property")
_CfprApExtpolRegistryType_Type = CfprApExtpolConnType
_CfprApExtpolRegistryType_Object = MibTableColumn
cfprApExtpolRegistryType = _CfprApExtpolRegistryType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 27),
    _CfprApExtpolRegistryType_Type()
)
cfprApExtpolRegistryType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryType.setDescription("Cisco Firepower extpol:Registry:type managed object property")
_CfprApExtpolRegistryVersion_Type = SnmpAdminString
_CfprApExtpolRegistryVersion_Object = MibTableColumn
cfprApExtpolRegistryVersion = _CfprApExtpolRegistryVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 14, 1, 28),
    _CfprApExtpolRegistryVersion_Type()
)
cfprApExtpolRegistryVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryVersion.setDescription("Cisco Firepower extpol:Registry:version managed object property")
_CfprApExtpolRegistryFsmTable_Object = MibTable
cfprApExtpolRegistryFsmTable = _CfprApExtpolRegistryFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15)
)
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTable.setDescription("Cisco Firepower extpol:RegistryFsm managed object table")
_CfprApExtpolRegistryFsmEntry_Object = MibTableRow
cfprApExtpolRegistryFsmEntry = _CfprApExtpolRegistryFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1)
)
cfprApExtpolRegistryFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolRegistryFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmEntry.setDescription("Entry for the cfprApExtpolRegistryFsmTable table.")
_CfprApExtpolRegistryFsmInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolRegistryFsmInstanceId_Object = MibTableColumn
cfprApExtpolRegistryFsmInstanceId = _CfprApExtpolRegistryFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 1),
    _CfprApExtpolRegistryFsmInstanceId_Type()
)
cfprApExtpolRegistryFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolRegistryFsmDn_Type = CfprApManagedObjectDn
_CfprApExtpolRegistryFsmDn_Object = MibTableColumn
cfprApExtpolRegistryFsmDn = _CfprApExtpolRegistryFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 2),
    _CfprApExtpolRegistryFsmDn_Type()
)
cfprApExtpolRegistryFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmDn.setDescription("Cisco Firepower extpol:RegistryFsm:dn managed object property")
_CfprApExtpolRegistryFsmRn_Type = SnmpAdminString
_CfprApExtpolRegistryFsmRn_Object = MibTableColumn
cfprApExtpolRegistryFsmRn = _CfprApExtpolRegistryFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 3),
    _CfprApExtpolRegistryFsmRn_Type()
)
cfprApExtpolRegistryFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRn.setDescription("Cisco Firepower extpol:RegistryFsm:rn managed object property")
_CfprApExtpolRegistryFsmCompletionTime_Type = DateAndTime
_CfprApExtpolRegistryFsmCompletionTime_Object = MibTableColumn
cfprApExtpolRegistryFsmCompletionTime = _CfprApExtpolRegistryFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 4),
    _CfprApExtpolRegistryFsmCompletionTime_Type()
)
cfprApExtpolRegistryFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmCompletionTime.setDescription("Cisco Firepower extpol:RegistryFsm:completionTime managed object property")
_CfprApExtpolRegistryFsmCurrentFsm_Type = CfprApExtpolRegistryFsmCurrentFsm
_CfprApExtpolRegistryFsmCurrentFsm_Object = MibTableColumn
cfprApExtpolRegistryFsmCurrentFsm = _CfprApExtpolRegistryFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 5),
    _CfprApExtpolRegistryFsmCurrentFsm_Type()
)
cfprApExtpolRegistryFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmCurrentFsm.setDescription("Cisco Firepower extpol:RegistryFsm:currentFsm managed object property")
_CfprApExtpolRegistryFsmDescrData_Type = SnmpAdminString
_CfprApExtpolRegistryFsmDescrData_Object = MibTableColumn
cfprApExtpolRegistryFsmDescrData = _CfprApExtpolRegistryFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 6),
    _CfprApExtpolRegistryFsmDescrData_Type()
)
cfprApExtpolRegistryFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmDescrData.setDescription("Cisco Firepower extpol:RegistryFsm:descr managed object property")
_CfprApExtpolRegistryFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApExtpolRegistryFsmFsmStatus_Object = MibTableColumn
cfprApExtpolRegistryFsmFsmStatus = _CfprApExtpolRegistryFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 7),
    _CfprApExtpolRegistryFsmFsmStatus_Type()
)
cfprApExtpolRegistryFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmFsmStatus.setDescription("Cisco Firepower extpol:RegistryFsm:fsmStatus managed object property")
_CfprApExtpolRegistryFsmProgress_Type = Gauge32
_CfprApExtpolRegistryFsmProgress_Object = MibTableColumn
cfprApExtpolRegistryFsmProgress = _CfprApExtpolRegistryFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 8),
    _CfprApExtpolRegistryFsmProgress_Type()
)
cfprApExtpolRegistryFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmProgress.setDescription("Cisco Firepower extpol:RegistryFsm:progress managed object property")
_CfprApExtpolRegistryFsmRmtErrCode_Type = Gauge32
_CfprApExtpolRegistryFsmRmtErrCode_Object = MibTableColumn
cfprApExtpolRegistryFsmRmtErrCode = _CfprApExtpolRegistryFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 9),
    _CfprApExtpolRegistryFsmRmtErrCode_Type()
)
cfprApExtpolRegistryFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtErrCode.setDescription("Cisco Firepower extpol:RegistryFsm:rmtErrCode managed object property")
_CfprApExtpolRegistryFsmRmtErrDescr_Type = SnmpAdminString
_CfprApExtpolRegistryFsmRmtErrDescr_Object = MibTableColumn
cfprApExtpolRegistryFsmRmtErrDescr = _CfprApExtpolRegistryFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 10),
    _CfprApExtpolRegistryFsmRmtErrDescr_Type()
)
cfprApExtpolRegistryFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtErrDescr.setDescription("Cisco Firepower extpol:RegistryFsm:rmtErrDescr managed object property")
_CfprApExtpolRegistryFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApExtpolRegistryFsmRmtRslt_Object = MibTableColumn
cfprApExtpolRegistryFsmRmtRslt = _CfprApExtpolRegistryFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 15, 1, 11),
    _CfprApExtpolRegistryFsmRmtRslt_Type()
)
cfprApExtpolRegistryFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmRmtRslt.setDescription("Cisco Firepower extpol:RegistryFsm:rmtRslt managed object property")
_CfprApExtpolRegistryFsmStageTable_Object = MibTable
cfprApExtpolRegistryFsmStageTable = _CfprApExtpolRegistryFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16)
)
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageTable.setDescription("Cisco Firepower extpol:RegistryFsmStage managed object table")
_CfprApExtpolRegistryFsmStageEntry_Object = MibTableRow
cfprApExtpolRegistryFsmStageEntry = _CfprApExtpolRegistryFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16, 1)
)
cfprApExtpolRegistryFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolRegistryFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageEntry.setDescription("Entry for the cfprApExtpolRegistryFsmStageTable table.")
_CfprApExtpolRegistryFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolRegistryFsmStageInstanceId_Object = MibTableColumn
cfprApExtpolRegistryFsmStageInstanceId = _CfprApExtpolRegistryFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16, 1, 1),
    _CfprApExtpolRegistryFsmStageInstanceId_Type()
)
cfprApExtpolRegistryFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolRegistryFsmStageDn_Type = CfprApManagedObjectDn
_CfprApExtpolRegistryFsmStageDn_Object = MibTableColumn
cfprApExtpolRegistryFsmStageDn = _CfprApExtpolRegistryFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16, 1, 2),
    _CfprApExtpolRegistryFsmStageDn_Type()
)
cfprApExtpolRegistryFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageDn.setDescription("Cisco Firepower extpol:RegistryFsmStage:dn managed object property")
_CfprApExtpolRegistryFsmStageRn_Type = SnmpAdminString
_CfprApExtpolRegistryFsmStageRn_Object = MibTableColumn
cfprApExtpolRegistryFsmStageRn = _CfprApExtpolRegistryFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16, 1, 3),
    _CfprApExtpolRegistryFsmStageRn_Type()
)
cfprApExtpolRegistryFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageRn.setDescription("Cisco Firepower extpol:RegistryFsmStage:rn managed object property")
_CfprApExtpolRegistryFsmStageDescrData_Type = SnmpAdminString
_CfprApExtpolRegistryFsmStageDescrData_Object = MibTableColumn
cfprApExtpolRegistryFsmStageDescrData = _CfprApExtpolRegistryFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16, 1, 4),
    _CfprApExtpolRegistryFsmStageDescrData_Type()
)
cfprApExtpolRegistryFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageDescrData.setDescription("Cisco Firepower extpol:RegistryFsmStage:descr managed object property")
_CfprApExtpolRegistryFsmStageLastUpdateTime_Type = DateAndTime
_CfprApExtpolRegistryFsmStageLastUpdateTime_Object = MibTableColumn
cfprApExtpolRegistryFsmStageLastUpdateTime = _CfprApExtpolRegistryFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16, 1, 5),
    _CfprApExtpolRegistryFsmStageLastUpdateTime_Type()
)
cfprApExtpolRegistryFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageLastUpdateTime.setDescription("Cisco Firepower extpol:RegistryFsmStage:lastUpdateTime managed object property")
_CfprApExtpolRegistryFsmStageName_Type = CfprApExtpolRegistryFsmStageName
_CfprApExtpolRegistryFsmStageName_Object = MibTableColumn
cfprApExtpolRegistryFsmStageName = _CfprApExtpolRegistryFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16, 1, 6),
    _CfprApExtpolRegistryFsmStageName_Type()
)
cfprApExtpolRegistryFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageName.setDescription("Cisco Firepower extpol:RegistryFsmStage:name managed object property")
_CfprApExtpolRegistryFsmStageOrder_Type = Gauge32
_CfprApExtpolRegistryFsmStageOrder_Object = MibTableColumn
cfprApExtpolRegistryFsmStageOrder = _CfprApExtpolRegistryFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16, 1, 7),
    _CfprApExtpolRegistryFsmStageOrder_Type()
)
cfprApExtpolRegistryFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageOrder.setDescription("Cisco Firepower extpol:RegistryFsmStage:order managed object property")
_CfprApExtpolRegistryFsmStageRetry_Type = Gauge32
_CfprApExtpolRegistryFsmStageRetry_Object = MibTableColumn
cfprApExtpolRegistryFsmStageRetry = _CfprApExtpolRegistryFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16, 1, 8),
    _CfprApExtpolRegistryFsmStageRetry_Type()
)
cfprApExtpolRegistryFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageRetry.setDescription("Cisco Firepower extpol:RegistryFsmStage:retry managed object property")
_CfprApExtpolRegistryFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApExtpolRegistryFsmStageStageStatus_Object = MibTableColumn
cfprApExtpolRegistryFsmStageStageStatus = _CfprApExtpolRegistryFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 16, 1, 9),
    _CfprApExtpolRegistryFsmStageStageStatus_Type()
)
cfprApExtpolRegistryFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmStageStageStatus.setDescription("Cisco Firepower extpol:RegistryFsmStage:stageStatus managed object property")
_CfprApExtpolRegistryFsmTaskTable_Object = MibTable
cfprApExtpolRegistryFsmTaskTable = _CfprApExtpolRegistryFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 17)
)
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskTable.setDescription("Cisco Firepower extpol:RegistryFsmTask managed object table")
_CfprApExtpolRegistryFsmTaskEntry_Object = MibTableRow
cfprApExtpolRegistryFsmTaskEntry = _CfprApExtpolRegistryFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 17, 1)
)
cfprApExtpolRegistryFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolRegistryFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskEntry.setDescription("Entry for the cfprApExtpolRegistryFsmTaskTable table.")
_CfprApExtpolRegistryFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolRegistryFsmTaskInstanceId_Object = MibTableColumn
cfprApExtpolRegistryFsmTaskInstanceId = _CfprApExtpolRegistryFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 17, 1, 1),
    _CfprApExtpolRegistryFsmTaskInstanceId_Type()
)
cfprApExtpolRegistryFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolRegistryFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApExtpolRegistryFsmTaskDn_Object = MibTableColumn
cfprApExtpolRegistryFsmTaskDn = _CfprApExtpolRegistryFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 17, 1, 2),
    _CfprApExtpolRegistryFsmTaskDn_Type()
)
cfprApExtpolRegistryFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskDn.setDescription("Cisco Firepower extpol:RegistryFsmTask:dn managed object property")
_CfprApExtpolRegistryFsmTaskRn_Type = SnmpAdminString
_CfprApExtpolRegistryFsmTaskRn_Object = MibTableColumn
cfprApExtpolRegistryFsmTaskRn = _CfprApExtpolRegistryFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 17, 1, 3),
    _CfprApExtpolRegistryFsmTaskRn_Type()
)
cfprApExtpolRegistryFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskRn.setDescription("Cisco Firepower extpol:RegistryFsmTask:rn managed object property")
_CfprApExtpolRegistryFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApExtpolRegistryFsmTaskCompletion_Object = MibTableColumn
cfprApExtpolRegistryFsmTaskCompletion = _CfprApExtpolRegistryFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 17, 1, 4),
    _CfprApExtpolRegistryFsmTaskCompletion_Type()
)
cfprApExtpolRegistryFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskCompletion.setDescription("Cisco Firepower extpol:RegistryFsmTask:completion managed object property")
_CfprApExtpolRegistryFsmTaskFlags_Type = CfprApFsmFlags
_CfprApExtpolRegistryFsmTaskFlags_Object = MibTableColumn
cfprApExtpolRegistryFsmTaskFlags = _CfprApExtpolRegistryFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 17, 1, 5),
    _CfprApExtpolRegistryFsmTaskFlags_Type()
)
cfprApExtpolRegistryFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskFlags.setDescription("Cisco Firepower extpol:RegistryFsmTask:flags managed object property")
_CfprApExtpolRegistryFsmTaskItem_Type = CfprApExtpolRegistryFsmTaskItem
_CfprApExtpolRegistryFsmTaskItem_Object = MibTableColumn
cfprApExtpolRegistryFsmTaskItem = _CfprApExtpolRegistryFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 17, 1, 6),
    _CfprApExtpolRegistryFsmTaskItem_Type()
)
cfprApExtpolRegistryFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskItem.setDescription("Cisco Firepower extpol:RegistryFsmTask:item managed object property")
_CfprApExtpolRegistryFsmTaskSeqId_Type = Gauge32
_CfprApExtpolRegistryFsmTaskSeqId_Object = MibTableColumn
cfprApExtpolRegistryFsmTaskSeqId = _CfprApExtpolRegistryFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 17, 1, 7),
    _CfprApExtpolRegistryFsmTaskSeqId_Type()
)
cfprApExtpolRegistryFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolRegistryFsmTaskSeqId.setDescription("Cisco Firepower extpol:RegistryFsmTask:seqId managed object property")
_CfprApExtpolSystemContextTable_Object = MibTable
cfprApExtpolSystemContextTable = _CfprApExtpolSystemContextTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18)
)
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextTable.setDescription("Cisco Firepower extpol:SystemContext managed object table")
_CfprApExtpolSystemContextEntry_Object = MibTableRow
cfprApExtpolSystemContextEntry = _CfprApExtpolSystemContextEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1)
)
cfprApExtpolSystemContextEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EXTPOL-MIB", "cfprApExtpolSystemContextInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextEntry.setDescription("Entry for the cfprApExtpolSystemContextTable table.")
_CfprApExtpolSystemContextInstanceId_Type = CfprApManagedObjectId
_CfprApExtpolSystemContextInstanceId_Object = MibTableColumn
cfprApExtpolSystemContextInstanceId = _CfprApExtpolSystemContextInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 1),
    _CfprApExtpolSystemContextInstanceId_Type()
)
cfprApExtpolSystemContextInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApExtpolSystemContextDn_Type = CfprApManagedObjectDn
_CfprApExtpolSystemContextDn_Object = MibTableColumn
cfprApExtpolSystemContextDn = _CfprApExtpolSystemContextDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 2),
    _CfprApExtpolSystemContextDn_Type()
)
cfprApExtpolSystemContextDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextDn.setDescription("Cisco Firepower extpol:SystemContext:dn managed object property")
_CfprApExtpolSystemContextRn_Type = SnmpAdminString
_CfprApExtpolSystemContextRn_Object = MibTableColumn
cfprApExtpolSystemContextRn = _CfprApExtpolSystemContextRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 3),
    _CfprApExtpolSystemContextRn_Type()
)
cfprApExtpolSystemContextRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextRn.setDescription("Cisco Firepower extpol:SystemContext:rn managed object property")
_CfprApExtpolSystemContextCapability_Type = CfprApExtpolAppCapability
_CfprApExtpolSystemContextCapability_Object = MibTableColumn
cfprApExtpolSystemContextCapability = _CfprApExtpolSystemContextCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 4),
    _CfprApExtpolSystemContextCapability_Type()
)
cfprApExtpolSystemContextCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextCapability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextCapability.setDescription("Cisco Firepower extpol:SystemContext:capability managed object property")
_CfprApExtpolSystemContextDescr_Type = SnmpAdminString
_CfprApExtpolSystemContextDescr_Object = MibTableColumn
cfprApExtpolSystemContextDescr = _CfprApExtpolSystemContextDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 5),
    _CfprApExtpolSystemContextDescr_Type()
)
cfprApExtpolSystemContextDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextDescr.setDescription("Cisco Firepower extpol:SystemContext:descr managed object property")
_CfprApExtpolSystemContextGuid_Type = SnmpAdminString
_CfprApExtpolSystemContextGuid_Object = MibTableColumn
cfprApExtpolSystemContextGuid = _CfprApExtpolSystemContextGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 6),
    _CfprApExtpolSystemContextGuid_Type()
)
cfprApExtpolSystemContextGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextGuid.setDescription("Cisco Firepower extpol:SystemContext:guid managed object property")
_CfprApExtpolSystemContextId_Type = Gauge32
_CfprApExtpolSystemContextId_Object = MibTableColumn
cfprApExtpolSystemContextId = _CfprApExtpolSystemContextId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 7),
    _CfprApExtpolSystemContextId_Type()
)
cfprApExtpolSystemContextId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextId.setDescription("Cisco Firepower extpol:SystemContext:id managed object property")
_CfprApExtpolSystemContextInterest_Type = CfprApExtpolAppCapability
_CfprApExtpolSystemContextInterest_Object = MibTableColumn
cfprApExtpolSystemContextInterest = _CfprApExtpolSystemContextInterest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 8),
    _CfprApExtpolSystemContextInterest_Type()
)
cfprApExtpolSystemContextInterest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextInterest.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextInterest.setDescription("Cisco Firepower extpol:SystemContext:interest managed object property")
_CfprApExtpolSystemContextIp_Type = InetAddressIPv4
_CfprApExtpolSystemContextIp_Object = MibTableColumn
cfprApExtpolSystemContextIp = _CfprApExtpolSystemContextIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 9),
    _CfprApExtpolSystemContextIp_Type()
)
cfprApExtpolSystemContextIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextIp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextIp.setDescription("Cisco Firepower extpol:SystemContext:ip managed object property")
_CfprApExtpolSystemContextIpv6addr_Type = InetAddressIPv6
_CfprApExtpolSystemContextIpv6addr_Object = MibTableColumn
cfprApExtpolSystemContextIpv6addr = _CfprApExtpolSystemContextIpv6addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 10),
    _CfprApExtpolSystemContextIpv6addr_Type()
)
cfprApExtpolSystemContextIpv6addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextIpv6addr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextIpv6addr.setDescription("Cisco Firepower extpol:SystemContext:ipv6addr managed object property")
_CfprApExtpolSystemContextModel_Type = SnmpAdminString
_CfprApExtpolSystemContextModel_Object = MibTableColumn
cfprApExtpolSystemContextModel = _CfprApExtpolSystemContextModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 11),
    _CfprApExtpolSystemContextModel_Type()
)
cfprApExtpolSystemContextModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextModel.setDescription("Cisco Firepower extpol:SystemContext:model managed object property")
_CfprApExtpolSystemContextName_Type = SnmpAdminString
_CfprApExtpolSystemContextName_Object = MibTableColumn
cfprApExtpolSystemContextName = _CfprApExtpolSystemContextName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 12),
    _CfprApExtpolSystemContextName_Type()
)
cfprApExtpolSystemContextName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextName.setDescription("Cisco Firepower extpol:SystemContext:name managed object property")
_CfprApExtpolSystemContextOwner_Type = SnmpAdminString
_CfprApExtpolSystemContextOwner_Object = MibTableColumn
cfprApExtpolSystemContextOwner = _CfprApExtpolSystemContextOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 13),
    _CfprApExtpolSystemContextOwner_Type()
)
cfprApExtpolSystemContextOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextOwner.setDescription("Cisco Firepower extpol:SystemContext:owner managed object property")
_CfprApExtpolSystemContextSite_Type = SnmpAdminString
_CfprApExtpolSystemContextSite_Object = MibTableColumn
cfprApExtpolSystemContextSite = _CfprApExtpolSystemContextSite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 14),
    _CfprApExtpolSystemContextSite_Type()
)
cfprApExtpolSystemContextSite.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextSite.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextSite.setDescription("Cisco Firepower extpol:SystemContext:site managed object property")
_CfprApExtpolSystemContextType_Type = CfprApExtpolConnType
_CfprApExtpolSystemContextType_Object = MibTableColumn
cfprApExtpolSystemContextType = _CfprApExtpolSystemContextType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 15),
    _CfprApExtpolSystemContextType_Type()
)
cfprApExtpolSystemContextType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextType.setDescription("Cisco Firepower extpol:SystemContext:type managed object property")
_CfprApExtpolSystemContextVersion_Type = SnmpAdminString
_CfprApExtpolSystemContextVersion_Object = MibTableColumn
cfprApExtpolSystemContextVersion = _CfprApExtpolSystemContextVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 24, 18, 1, 16),
    _CfprApExtpolSystemContextVersion_Type()
)
cfprApExtpolSystemContextVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApExtpolSystemContextVersion.setDescription("Cisco Firepower extpol:SystemContext:version managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-EXTPOL-MIB",
    **{"cfprApExtpolObjects": cfprApExtpolObjects,
       "cfprApExtpolClientTable": cfprApExtpolClientTable,
       "cfprApExtpolClientEntry": cfprApExtpolClientEntry,
       "cfprApExtpolClientInstanceId": cfprApExtpolClientInstanceId,
       "cfprApExtpolClientDn": cfprApExtpolClientDn,
       "cfprApExtpolClientRn": cfprApExtpolClientRn,
       "cfprApExtpolClientCapability": cfprApExtpolClientCapability,
       "cfprApExtpolClientConnProtocol": cfprApExtpolClientConnProtocol,
       "cfprApExtpolClientDescr": cfprApExtpolClientDescr,
       "cfprApExtpolClientGracePeriodUsed": cfprApExtpolClientGracePeriodUsed,
       "cfprApExtpolClientGuid": cfprApExtpolClientGuid,
       "cfprApExtpolClientHost": cfprApExtpolClientHost,
       "cfprApExtpolClientId": cfprApExtpolClientId,
       "cfprApExtpolClientInterest": cfprApExtpolClientInterest,
       "cfprApExtpolClientIp": cfprApExtpolClientIp,
       "cfprApExtpolClientIpv6": cfprApExtpolClientIpv6,
       "cfprApExtpolClientLastPollTs": cfprApExtpolClientLastPollTs,
       "cfprApExtpolClientLicState": cfprApExtpolClientLicState,
       "cfprApExtpolClientName": cfprApExtpolClientName,
       "cfprApExtpolClientOperState": cfprApExtpolClientOperState,
       "cfprApExtpolClientOwner": cfprApExtpolClientOwner,
       "cfprApExtpolClientSite": cfprApExtpolClientSite,
       "cfprApExtpolClientSuspendState": cfprApExtpolClientSuspendState,
       "cfprApExtpolClientType": cfprApExtpolClientType,
       "cfprApExtpolClientVersion": cfprApExtpolClientVersion,
       "cfprApExtpolClientContTable": cfprApExtpolClientContTable,
       "cfprApExtpolClientContEntry": cfprApExtpolClientContEntry,
       "cfprApExtpolClientContInstanceId": cfprApExtpolClientContInstanceId,
       "cfprApExtpolClientContDn": cfprApExtpolClientContDn,
       "cfprApExtpolClientContRn": cfprApExtpolClientContRn,
       "cfprApExtpolClientContGenNum": cfprApExtpolClientContGenNum,
       "cfprApExtpolControllerTable": cfprApExtpolControllerTable,
       "cfprApExtpolControllerEntry": cfprApExtpolControllerEntry,
       "cfprApExtpolControllerInstanceId": cfprApExtpolControllerInstanceId,
       "cfprApExtpolControllerDn": cfprApExtpolControllerDn,
       "cfprApExtpolControllerRn": cfprApExtpolControllerRn,
       "cfprApExtpolControllerCapability": cfprApExtpolControllerCapability,
       "cfprApExtpolControllerConnProtocol": cfprApExtpolControllerConnProtocol,
       "cfprApExtpolControllerHost": cfprApExtpolControllerHost,
       "cfprApExtpolControllerId": cfprApExtpolControllerId,
       "cfprApExtpolControllerInterest": cfprApExtpolControllerInterest,
       "cfprApExtpolControllerIp": cfprApExtpolControllerIp,
       "cfprApExtpolControllerIpv6": cfprApExtpolControllerIpv6,
       "cfprApExtpolControllerLastPollTs": cfprApExtpolControllerLastPollTs,
       "cfprApExtpolControllerName": cfprApExtpolControllerName,
       "cfprApExtpolControllerOperState": cfprApExtpolControllerOperState,
       "cfprApExtpolControllerType": cfprApExtpolControllerType,
       "cfprApExtpolControllerVersion": cfprApExtpolControllerVersion,
       "cfprApExtpolControllerContTable": cfprApExtpolControllerContTable,
       "cfprApExtpolControllerContEntry": cfprApExtpolControllerContEntry,
       "cfprApExtpolControllerContInstanceId": cfprApExtpolControllerContInstanceId,
       "cfprApExtpolControllerContDn": cfprApExtpolControllerContDn,
       "cfprApExtpolControllerContRn": cfprApExtpolControllerContRn,
       "cfprApExtpolControllerContGenNum": cfprApExtpolControllerContGenNum,
       "cfprApExtpolEpTable": cfprApExtpolEpTable,
       "cfprApExtpolEpEntry": cfprApExtpolEpEntry,
       "cfprApExtpolEpInstanceId": cfprApExtpolEpInstanceId,
       "cfprApExtpolEpDn": cfprApExtpolEpDn,
       "cfprApExtpolEpRn": cfprApExtpolEpRn,
       "cfprApExtpolEpFsmDescr": cfprApExtpolEpFsmDescr,
       "cfprApExtpolEpFsmPrev": cfprApExtpolEpFsmPrev,
       "cfprApExtpolEpFsmProgr": cfprApExtpolEpFsmProgr,
       "cfprApExtpolEpFsmRmtInvErrCode": cfprApExtpolEpFsmRmtInvErrCode,
       "cfprApExtpolEpFsmRmtInvErrDescr": cfprApExtpolEpFsmRmtInvErrDescr,
       "cfprApExtpolEpFsmRmtInvRslt": cfprApExtpolEpFsmRmtInvRslt,
       "cfprApExtpolEpFsmStageDescr": cfprApExtpolEpFsmStageDescr,
       "cfprApExtpolEpFsmStamp": cfprApExtpolEpFsmStamp,
       "cfprApExtpolEpFsmStatus": cfprApExtpolEpFsmStatus,
       "cfprApExtpolEpFsmTry": cfprApExtpolEpFsmTry,
       "cfprApExtpolEpFsmTable": cfprApExtpolEpFsmTable,
       "cfprApExtpolEpFsmEntry": cfprApExtpolEpFsmEntry,
       "cfprApExtpolEpFsmInstanceId": cfprApExtpolEpFsmInstanceId,
       "cfprApExtpolEpFsmDn": cfprApExtpolEpFsmDn,
       "cfprApExtpolEpFsmRn": cfprApExtpolEpFsmRn,
       "cfprApExtpolEpFsmCompletionTime": cfprApExtpolEpFsmCompletionTime,
       "cfprApExtpolEpFsmCurrentFsm": cfprApExtpolEpFsmCurrentFsm,
       "cfprApExtpolEpFsmDescrData": cfprApExtpolEpFsmDescrData,
       "cfprApExtpolEpFsmFsmStatus": cfprApExtpolEpFsmFsmStatus,
       "cfprApExtpolEpFsmProgress": cfprApExtpolEpFsmProgress,
       "cfprApExtpolEpFsmRmtErrCode": cfprApExtpolEpFsmRmtErrCode,
       "cfprApExtpolEpFsmRmtErrDescr": cfprApExtpolEpFsmRmtErrDescr,
       "cfprApExtpolEpFsmRmtRslt": cfprApExtpolEpFsmRmtRslt,
       "cfprApExtpolEpFsmStageTable": cfprApExtpolEpFsmStageTable,
       "cfprApExtpolEpFsmStageEntry": cfprApExtpolEpFsmStageEntry,
       "cfprApExtpolEpFsmStageInstanceId": cfprApExtpolEpFsmStageInstanceId,
       "cfprApExtpolEpFsmStageDn": cfprApExtpolEpFsmStageDn,
       "cfprApExtpolEpFsmStageRn": cfprApExtpolEpFsmStageRn,
       "cfprApExtpolEpFsmStageDescrData": cfprApExtpolEpFsmStageDescrData,
       "cfprApExtpolEpFsmStageLastUpdateTime": cfprApExtpolEpFsmStageLastUpdateTime,
       "cfprApExtpolEpFsmStageName": cfprApExtpolEpFsmStageName,
       "cfprApExtpolEpFsmStageOrder": cfprApExtpolEpFsmStageOrder,
       "cfprApExtpolEpFsmStageRetry": cfprApExtpolEpFsmStageRetry,
       "cfprApExtpolEpFsmStageStageStatus": cfprApExtpolEpFsmStageStageStatus,
       "cfprApExtpolEpFsmTaskTable": cfprApExtpolEpFsmTaskTable,
       "cfprApExtpolEpFsmTaskEntry": cfprApExtpolEpFsmTaskEntry,
       "cfprApExtpolEpFsmTaskInstanceId": cfprApExtpolEpFsmTaskInstanceId,
       "cfprApExtpolEpFsmTaskDn": cfprApExtpolEpFsmTaskDn,
       "cfprApExtpolEpFsmTaskRn": cfprApExtpolEpFsmTaskRn,
       "cfprApExtpolEpFsmTaskCompletion": cfprApExtpolEpFsmTaskCompletion,
       "cfprApExtpolEpFsmTaskFlags": cfprApExtpolEpFsmTaskFlags,
       "cfprApExtpolEpFsmTaskItem": cfprApExtpolEpFsmTaskItem,
       "cfprApExtpolEpFsmTaskSeqId": cfprApExtpolEpFsmTaskSeqId,
       "cfprApExtpolProviderTable": cfprApExtpolProviderTable,
       "cfprApExtpolProviderEntry": cfprApExtpolProviderEntry,
       "cfprApExtpolProviderInstanceId": cfprApExtpolProviderInstanceId,
       "cfprApExtpolProviderDn": cfprApExtpolProviderDn,
       "cfprApExtpolProviderRn": cfprApExtpolProviderRn,
       "cfprApExtpolProviderCapability": cfprApExtpolProviderCapability,
       "cfprApExtpolProviderConnProtocol": cfprApExtpolProviderConnProtocol,
       "cfprApExtpolProviderFsmDescr": cfprApExtpolProviderFsmDescr,
       "cfprApExtpolProviderFsmPrev": cfprApExtpolProviderFsmPrev,
       "cfprApExtpolProviderFsmProgr": cfprApExtpolProviderFsmProgr,
       "cfprApExtpolProviderFsmRmtInvErrCode": cfprApExtpolProviderFsmRmtInvErrCode,
       "cfprApExtpolProviderFsmRmtInvErrDescr": cfprApExtpolProviderFsmRmtInvErrDescr,
       "cfprApExtpolProviderFsmRmtInvRslt": cfprApExtpolProviderFsmRmtInvRslt,
       "cfprApExtpolProviderFsmStageDescr": cfprApExtpolProviderFsmStageDescr,
       "cfprApExtpolProviderFsmStamp": cfprApExtpolProviderFsmStamp,
       "cfprApExtpolProviderFsmStatus": cfprApExtpolProviderFsmStatus,
       "cfprApExtpolProviderFsmTry": cfprApExtpolProviderFsmTry,
       "cfprApExtpolProviderHost": cfprApExtpolProviderHost,
       "cfprApExtpolProviderId": cfprApExtpolProviderId,
       "cfprApExtpolProviderInterest": cfprApExtpolProviderInterest,
       "cfprApExtpolProviderIp": cfprApExtpolProviderIp,
       "cfprApExtpolProviderIpv6": cfprApExtpolProviderIpv6,
       "cfprApExtpolProviderLastPollTs": cfprApExtpolProviderLastPollTs,
       "cfprApExtpolProviderName": cfprApExtpolProviderName,
       "cfprApExtpolProviderOperState": cfprApExtpolProviderOperState,
       "cfprApExtpolProviderType": cfprApExtpolProviderType,
       "cfprApExtpolProviderVersion": cfprApExtpolProviderVersion,
       "cfprApExtpolProviderContTable": cfprApExtpolProviderContTable,
       "cfprApExtpolProviderContEntry": cfprApExtpolProviderContEntry,
       "cfprApExtpolProviderContInstanceId": cfprApExtpolProviderContInstanceId,
       "cfprApExtpolProviderContDn": cfprApExtpolProviderContDn,
       "cfprApExtpolProviderContRn": cfprApExtpolProviderContRn,
       "cfprApExtpolProviderContGenNum": cfprApExtpolProviderContGenNum,
       "cfprApExtpolProviderFsmTable": cfprApExtpolProviderFsmTable,
       "cfprApExtpolProviderFsmEntry": cfprApExtpolProviderFsmEntry,
       "cfprApExtpolProviderFsmInstanceId": cfprApExtpolProviderFsmInstanceId,
       "cfprApExtpolProviderFsmDn": cfprApExtpolProviderFsmDn,
       "cfprApExtpolProviderFsmRn": cfprApExtpolProviderFsmRn,
       "cfprApExtpolProviderFsmCompletionTime": cfprApExtpolProviderFsmCompletionTime,
       "cfprApExtpolProviderFsmCurrentFsm": cfprApExtpolProviderFsmCurrentFsm,
       "cfprApExtpolProviderFsmDescrData": cfprApExtpolProviderFsmDescrData,
       "cfprApExtpolProviderFsmFsmStatus": cfprApExtpolProviderFsmFsmStatus,
       "cfprApExtpolProviderFsmProgress": cfprApExtpolProviderFsmProgress,
       "cfprApExtpolProviderFsmRmtErrCode": cfprApExtpolProviderFsmRmtErrCode,
       "cfprApExtpolProviderFsmRmtErrDescr": cfprApExtpolProviderFsmRmtErrDescr,
       "cfprApExtpolProviderFsmRmtRslt": cfprApExtpolProviderFsmRmtRslt,
       "cfprApExtpolProviderFsmStageTable": cfprApExtpolProviderFsmStageTable,
       "cfprApExtpolProviderFsmStageEntry": cfprApExtpolProviderFsmStageEntry,
       "cfprApExtpolProviderFsmStageInstanceId": cfprApExtpolProviderFsmStageInstanceId,
       "cfprApExtpolProviderFsmStageDn": cfprApExtpolProviderFsmStageDn,
       "cfprApExtpolProviderFsmStageRn": cfprApExtpolProviderFsmStageRn,
       "cfprApExtpolProviderFsmStageDescrData": cfprApExtpolProviderFsmStageDescrData,
       "cfprApExtpolProviderFsmStageLastUpdateTime": cfprApExtpolProviderFsmStageLastUpdateTime,
       "cfprApExtpolProviderFsmStageName": cfprApExtpolProviderFsmStageName,
       "cfprApExtpolProviderFsmStageOrder": cfprApExtpolProviderFsmStageOrder,
       "cfprApExtpolProviderFsmStageRetry": cfprApExtpolProviderFsmStageRetry,
       "cfprApExtpolProviderFsmStageStageStatus": cfprApExtpolProviderFsmStageStageStatus,
       "cfprApExtpolProviderFsmTaskTable": cfprApExtpolProviderFsmTaskTable,
       "cfprApExtpolProviderFsmTaskEntry": cfprApExtpolProviderFsmTaskEntry,
       "cfprApExtpolProviderFsmTaskInstanceId": cfprApExtpolProviderFsmTaskInstanceId,
       "cfprApExtpolProviderFsmTaskDn": cfprApExtpolProviderFsmTaskDn,
       "cfprApExtpolProviderFsmTaskRn": cfprApExtpolProviderFsmTaskRn,
       "cfprApExtpolProviderFsmTaskCompletion": cfprApExtpolProviderFsmTaskCompletion,
       "cfprApExtpolProviderFsmTaskFlags": cfprApExtpolProviderFsmTaskFlags,
       "cfprApExtpolProviderFsmTaskItem": cfprApExtpolProviderFsmTaskItem,
       "cfprApExtpolProviderFsmTaskSeqId": cfprApExtpolProviderFsmTaskSeqId,
       "cfprApExtpolRegistryTable": cfprApExtpolRegistryTable,
       "cfprApExtpolRegistryEntry": cfprApExtpolRegistryEntry,
       "cfprApExtpolRegistryInstanceId": cfprApExtpolRegistryInstanceId,
       "cfprApExtpolRegistryDn": cfprApExtpolRegistryDn,
       "cfprApExtpolRegistryRn": cfprApExtpolRegistryRn,
       "cfprApExtpolRegistryCapability": cfprApExtpolRegistryCapability,
       "cfprApExtpolRegistryConnProtocol": cfprApExtpolRegistryConnProtocol,
       "cfprApExtpolRegistryFsmDescr": cfprApExtpolRegistryFsmDescr,
       "cfprApExtpolRegistryFsmPrev": cfprApExtpolRegistryFsmPrev,
       "cfprApExtpolRegistryFsmProgr": cfprApExtpolRegistryFsmProgr,
       "cfprApExtpolRegistryFsmRmtInvErrCode": cfprApExtpolRegistryFsmRmtInvErrCode,
       "cfprApExtpolRegistryFsmRmtInvErrDescr": cfprApExtpolRegistryFsmRmtInvErrDescr,
       "cfprApExtpolRegistryFsmRmtInvRslt": cfprApExtpolRegistryFsmRmtInvRslt,
       "cfprApExtpolRegistryFsmStageDescr": cfprApExtpolRegistryFsmStageDescr,
       "cfprApExtpolRegistryFsmStamp": cfprApExtpolRegistryFsmStamp,
       "cfprApExtpolRegistryFsmStatus": cfprApExtpolRegistryFsmStatus,
       "cfprApExtpolRegistryFsmTry": cfprApExtpolRegistryFsmTry,
       "cfprApExtpolRegistryGenNum": cfprApExtpolRegistryGenNum,
       "cfprApExtpolRegistryGuid": cfprApExtpolRegistryGuid,
       "cfprApExtpolRegistryHost": cfprApExtpolRegistryHost,
       "cfprApExtpolRegistryId": cfprApExtpolRegistryId,
       "cfprApExtpolRegistryIdCount": cfprApExtpolRegistryIdCount,
       "cfprApExtpolRegistryInterest": cfprApExtpolRegistryInterest,
       "cfprApExtpolRegistryIp": cfprApExtpolRegistryIp,
       "cfprApExtpolRegistryIpv6": cfprApExtpolRegistryIpv6,
       "cfprApExtpolRegistryLastPollTs": cfprApExtpolRegistryLastPollTs,
       "cfprApExtpolRegistryName": cfprApExtpolRegistryName,
       "cfprApExtpolRegistryOperState": cfprApExtpolRegistryOperState,
       "cfprApExtpolRegistryType": cfprApExtpolRegistryType,
       "cfprApExtpolRegistryVersion": cfprApExtpolRegistryVersion,
       "cfprApExtpolRegistryFsmTable": cfprApExtpolRegistryFsmTable,
       "cfprApExtpolRegistryFsmEntry": cfprApExtpolRegistryFsmEntry,
       "cfprApExtpolRegistryFsmInstanceId": cfprApExtpolRegistryFsmInstanceId,
       "cfprApExtpolRegistryFsmDn": cfprApExtpolRegistryFsmDn,
       "cfprApExtpolRegistryFsmRn": cfprApExtpolRegistryFsmRn,
       "cfprApExtpolRegistryFsmCompletionTime": cfprApExtpolRegistryFsmCompletionTime,
       "cfprApExtpolRegistryFsmCurrentFsm": cfprApExtpolRegistryFsmCurrentFsm,
       "cfprApExtpolRegistryFsmDescrData": cfprApExtpolRegistryFsmDescrData,
       "cfprApExtpolRegistryFsmFsmStatus": cfprApExtpolRegistryFsmFsmStatus,
       "cfprApExtpolRegistryFsmProgress": cfprApExtpolRegistryFsmProgress,
       "cfprApExtpolRegistryFsmRmtErrCode": cfprApExtpolRegistryFsmRmtErrCode,
       "cfprApExtpolRegistryFsmRmtErrDescr": cfprApExtpolRegistryFsmRmtErrDescr,
       "cfprApExtpolRegistryFsmRmtRslt": cfprApExtpolRegistryFsmRmtRslt,
       "cfprApExtpolRegistryFsmStageTable": cfprApExtpolRegistryFsmStageTable,
       "cfprApExtpolRegistryFsmStageEntry": cfprApExtpolRegistryFsmStageEntry,
       "cfprApExtpolRegistryFsmStageInstanceId": cfprApExtpolRegistryFsmStageInstanceId,
       "cfprApExtpolRegistryFsmStageDn": cfprApExtpolRegistryFsmStageDn,
       "cfprApExtpolRegistryFsmStageRn": cfprApExtpolRegistryFsmStageRn,
       "cfprApExtpolRegistryFsmStageDescrData": cfprApExtpolRegistryFsmStageDescrData,
       "cfprApExtpolRegistryFsmStageLastUpdateTime": cfprApExtpolRegistryFsmStageLastUpdateTime,
       "cfprApExtpolRegistryFsmStageName": cfprApExtpolRegistryFsmStageName,
       "cfprApExtpolRegistryFsmStageOrder": cfprApExtpolRegistryFsmStageOrder,
       "cfprApExtpolRegistryFsmStageRetry": cfprApExtpolRegistryFsmStageRetry,
       "cfprApExtpolRegistryFsmStageStageStatus": cfprApExtpolRegistryFsmStageStageStatus,
       "cfprApExtpolRegistryFsmTaskTable": cfprApExtpolRegistryFsmTaskTable,
       "cfprApExtpolRegistryFsmTaskEntry": cfprApExtpolRegistryFsmTaskEntry,
       "cfprApExtpolRegistryFsmTaskInstanceId": cfprApExtpolRegistryFsmTaskInstanceId,
       "cfprApExtpolRegistryFsmTaskDn": cfprApExtpolRegistryFsmTaskDn,
       "cfprApExtpolRegistryFsmTaskRn": cfprApExtpolRegistryFsmTaskRn,
       "cfprApExtpolRegistryFsmTaskCompletion": cfprApExtpolRegistryFsmTaskCompletion,
       "cfprApExtpolRegistryFsmTaskFlags": cfprApExtpolRegistryFsmTaskFlags,
       "cfprApExtpolRegistryFsmTaskItem": cfprApExtpolRegistryFsmTaskItem,
       "cfprApExtpolRegistryFsmTaskSeqId": cfprApExtpolRegistryFsmTaskSeqId,
       "cfprApExtpolSystemContextTable": cfprApExtpolSystemContextTable,
       "cfprApExtpolSystemContextEntry": cfprApExtpolSystemContextEntry,
       "cfprApExtpolSystemContextInstanceId": cfprApExtpolSystemContextInstanceId,
       "cfprApExtpolSystemContextDn": cfprApExtpolSystemContextDn,
       "cfprApExtpolSystemContextRn": cfprApExtpolSystemContextRn,
       "cfprApExtpolSystemContextCapability": cfprApExtpolSystemContextCapability,
       "cfprApExtpolSystemContextDescr": cfprApExtpolSystemContextDescr,
       "cfprApExtpolSystemContextGuid": cfprApExtpolSystemContextGuid,
       "cfprApExtpolSystemContextId": cfprApExtpolSystemContextId,
       "cfprApExtpolSystemContextInterest": cfprApExtpolSystemContextInterest,
       "cfprApExtpolSystemContextIp": cfprApExtpolSystemContextIp,
       "cfprApExtpolSystemContextIpv6addr": cfprApExtpolSystemContextIpv6addr,
       "cfprApExtpolSystemContextModel": cfprApExtpolSystemContextModel,
       "cfprApExtpolSystemContextName": cfprApExtpolSystemContextName,
       "cfprApExtpolSystemContextOwner": cfprApExtpolSystemContextOwner,
       "cfprApExtpolSystemContextSite": cfprApExtpolSystemContextSite,
       "cfprApExtpolSystemContextType": cfprApExtpolSystemContextType,
       "cfprApExtpolSystemContextVersion": cfprApExtpolSystemContextVersion}
)
