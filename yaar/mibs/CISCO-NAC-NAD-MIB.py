# SNMP MIB module (CISCO-NAC-NAD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NAC-NAD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:35 2026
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

(CnnEouAuthType,
 CnnEouDeviceType,
 CnnEouPostureToken,
 CnnEouPostureTokenString,
 CnnEouState) = mibBuilder.importSymbols(
    "CISCO-NAC-TC-MIB",
    "CnnEouAuthType",
    "CnnEouDeviceType",
    "CnnEouPostureToken",
    "CnnEouPostureTokenString",
    "CnnEouState")

(CpgPolicyNameOrEmpty,) = mibBuilder.importSymbols(
    "CISCO-POLICY-GROUP-MIB",
    "CpgPolicyNameOrEmpty")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoURLString,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString")

(InterfaceIndex,
 InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType",
    "InetPortNumber")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoNacNadMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484)
)
if mibBuilder.loadTexts:
    ciscoNacNadMIB.setRevisions(
        ("2008-06-23 00:00",
         "2007-11-12 00:00",
         "2007-02-23 00:00",
         "2005-06-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoNacNadMIB.setLastUpdated("200806230000Z")
if mibBuilder.loadTexts:
    ciscoNacNadMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNacNadMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-nac@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoNacNadMIB.setDescription("This MIB module is for the configuration of a Network Access Device (NAD) on the Cisco Network Admission Control (NAC) system. EndPoint -------------- NAD ------- AAA ------ PVS (SecurApp) EAPoUDP/802.1x RADIUS HCAP (Plugin) (PA) Cisco NAC system The Cisco Network Admission Control (NAC) security solution offers a systems approach to customers for ensuring endpoint device compliancy and vulnerability checks prior to production access to the network. Cisco refers to these compliancy checks as posture validations. The intent of this systems approach is to prevent the spread of works, viruses, and rogue applications across the network. This systems approach requires integration with third party end point security applications, as well as endpoint security servers. The Network Access Device (NAD) enforces network access control privileges by controlling which endpoint devices have access to network destinations and services reachable through that NAD. Endpoint devices that do not have the PA installed, enabled, or cannot otherwise respond to the NAD posture challenges are considered non-responsive hosts. Upon recognition of an incoming endpoint device at L2 or L3, the NAD issues a challenge to the endpoint device for posture credentials. Endpoint devices with a PA will recognize the challenge and respond with the necessary posture credentials. The NAD acts as a relay agent between the endpoint device and AAA server for all messages in the posture validation exchange. Once the validation is complete, the NAD enforces the access policy profile downloaded from the AAA Server, e.g. (i) provide full access (ii) deny all access through the NAD restrict access (quarantine) or (iii) some intermediate level of network access restriction or quarantine. Between posture revalidations, the NAD may issue periodic status queries to determine that the each endpoint device using the NAD is still the same device that was first postured, and that the endpoint device's posture credentials have not changed. This mechanism is a challenge response protocol that does not involve the AAA Server nor does it require the posture plugins to resend any credentials. It is used to trigger a full posture revalidation with the AAA Server when the endpoint device's credentials have changed (e.g. to revalidate the host endpoint device after remediation), or a new host endpoint device connects with a previously authorized IP address. The NAD supports a local exception list based on IP, MAC address or device type so that certain endpoint devices can bypass the posture validation process based on system administrator configuration. Also, the NAD may be configured to query the AAA server for access policies associated with endpoint devices that do not have a Posture Agent installed, clientless host endpoint devices. Posture Validation occurs when a NAC-enabled network access device (NAC) detects an endpoint device attempting to connect or use its network resources and it issues the endpoint device a posture challenge. An endpoint device with a resident posture agent will respond to the challenge with sets of posture credentials from one or more posture plugins which can detail the state of the various hardware and software components on the endpoint device. The posture agent response is forwarded by the network access device to an AAA server which may in turn delegate parts of the decision to posture validation server. Evaluation of the credentials against posture validation policies results in an authorization decision or posture token, representing the endpoint device's relative compliance to the network compliance policy. The AAA server then sends the respective network access profile to the network access device for enforcement of the endpoint device authorization. The Cisco Technology consists of the following: Endpoint Device - Any host attempting to connect or use the resource of a network. - e.g., a personal computer, personal data digital assistant, or data server, or other network attached device. NAD - Network Access Device that enforces network access control policies through layer 2 or layer 3 challenge-responses with a network enabled Endpoint device. PC - Posture Credentials that describe the state of an application and/or operating system that is running on an endpoint device at the time a layer 2 or layer 3 challenge response is issued by a NAD. PP - Posture Plugin. A module implemented by an application or agent provider that is responsible for supplying the relevant posture credentials for the application or agent. PA - Posture Agent. Host agent software that serves as a broker on the host for aggregating credential from potentially multiple posture plugins and communicating with the network. CTA - Cisco Trust Agent. Cisco's implementation of the posture agent. EAP - Extensible Authentication Protocol. An extension to PPP. EOU - Extensible Authentication Protocol over UDP. ACS/AAA - Cisco Secure Access Control Server. The primary authorization server that is the network policy decision point and is extended to support posture validation. PVS - Posture Validation Server. UCT - Un Conditional Transition. Clientless - Client without Cisco Posture Agent. Tag - Tag is a policy specifier which is mapped to a policy template based on specific rules. The Tag allows network administrators to define enforcement policies on local device and have a RADIUS server specify the policy Template to be enforced.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoNacNadMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoNacNadMIBNotifs = _CiscoNacNadMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 0)
)
_CiscoNacNadMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNacNadMIBObjects = _CiscoNacNadMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1)
)
_CnnEouGlobalObjects_ObjectIdentity = ObjectIdentity
cnnEouGlobalObjects = _CnnEouGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1)
)
_CnnEouVersion_Type = Unsigned32
_CnnEouVersion_Object = MibScalar
cnnEouVersion = _CnnEouVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 1),
    _CnnEouVersion_Type()
)
cnnEouVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouVersion.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouVersion.setDescription("The version of EOU in use on the local system. Value zero indicates the version can not be determined.")
_CnnEouEnabled_Type = TruthValue
_CnnEouEnabled_Object = MibScalar
cnnEouEnabled = _CnnEouEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 2),
    _CnnEouEnabled_Type()
)
cnnEouEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouEnabled.setDescription("Indicates whether the posture validation via EOU is globally enabled or disabled in the device.")
_CnnEouAllowClientless_Type = TruthValue
_CnnEouAllowClientless_Object = MibScalar
cnnEouAllowClientless = _CnnEouAllowClientless_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 3),
    _CnnEouAllowClientless_Type()
)
cnnEouAllowClientless.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouAllowClientless.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAllowClientless.setDescription("Indicates whether to allow authentication of clientless hosts (system that does not run Cisco Trust Agent).")
_CnnEouAllowIpStationId_Type = TruthValue
_CnnEouAllowIpStationId_Object = MibScalar
cnnEouAllowIpStationId = _CnnEouAllowIpStationId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 4),
    _CnnEouAllowIpStationId_Type()
)
cnnEouAllowIpStationId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouAllowIpStationId.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAllowIpStationId.setDescription("It indicates whether to send the host IP address in the calling station ID field of RADIUS request.")
_CnnEouLoggingEnabled_Type = TruthValue
_CnnEouLoggingEnabled_Object = MibScalar
cnnEouLoggingEnabled = _CnnEouLoggingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 5),
    _CnnEouLoggingEnabled_Type()
)
cnnEouLoggingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouLoggingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouLoggingEnabled.setDescription("To enable or disable EOU system logging events. Set to 'true' to enable syslog message at an informational level (syslog level 6).")
_CnnEouMaxRetry_Type = Integer32
_CnnEouMaxRetry_Object = MibScalar
cnnEouMaxRetry = _CnnEouMaxRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 6),
    _CnnEouMaxRetry_Type()
)
cnnEouMaxRetry.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouMaxRetry.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouMaxRetry.setDescription("The number of maximum retry attempts for EOU.")
_CnnEouPort_Type = InetPortNumber
_CnnEouPort_Object = MibScalar
cnnEouPort = _CnnEouPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 7),
    _CnnEouPort_Type()
)
cnnEouPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouPort.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouPort.setDescription("The UDP port for EOU. The port cannot conflict with other UDP application.")
_CnnEouRateLimit_Type = Unsigned32
_CnnEouRateLimit_Object = MibScalar
cnnEouRateLimit = _CnnEouRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 8),
    _CnnEouRateLimit_Type()
)
cnnEouRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouRateLimit.setDescription("The number of clients that can be simultaneously validated. Set the rate limit to 0 (zero), rate limiting will be turned off. If the rate limit is set to 100 and there are 101 clients, validation will not occur until one drop off.")
_CnnEouTimeoutAAA_Type = Unsigned32
_CnnEouTimeoutAAA_Object = MibScalar
cnnEouTimeoutAAA = _CnnEouTimeoutAAA_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 9),
    _CnnEouTimeoutAAA_Type()
)
cnnEouTimeoutAAA.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouTimeoutAAA.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouTimeoutAAA.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouTimeoutAAA.setDescription("Timeout period used by NAD with AAA (Authentication, Authorization and Accounting.")
_CnnEouTimeoutHoldPeriod_Type = Unsigned32
_CnnEouTimeoutHoldPeriod_Object = MibScalar
cnnEouTimeoutHoldPeriod = _CnnEouTimeoutHoldPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 10),
    _CnnEouTimeoutHoldPeriod_Type()
)
cnnEouTimeoutHoldPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouTimeoutHoldPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouTimeoutHoldPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouTimeoutHoldPeriod.setDescription("Length of time that can elapse before the client sessions are purged from the system due to client inactivity.")
_CnnEouTimeoutRetransmit_Type = Unsigned32
_CnnEouTimeoutRetransmit_Object = MibScalar
cnnEouTimeoutRetransmit = _CnnEouTimeoutRetransmit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 11),
    _CnnEouTimeoutRetransmit_Type()
)
cnnEouTimeoutRetransmit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouTimeoutRetransmit.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouTimeoutRetransmit.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouTimeoutRetransmit.setDescription("The timeout period for the EOU message retransmitted.")
_CnnEouTimeoutRevalidation_Type = Unsigned32
_CnnEouTimeoutRevalidation_Object = MibScalar
cnnEouTimeoutRevalidation = _CnnEouTimeoutRevalidation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 12),
    _CnnEouTimeoutRevalidation_Type()
)
cnnEouTimeoutRevalidation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouTimeoutRevalidation.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouTimeoutRevalidation.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouTimeoutRevalidation.setDescription("The timeout period for the revalidation. Setting this object to 0 will globally disable periodic revalidation on this device.")
_CnnEouTimeoutStatusQuery_Type = Unsigned32
_CnnEouTimeoutStatusQuery_Object = MibScalar
cnnEouTimeoutStatusQuery = _CnnEouTimeoutStatusQuery_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 13),
    _CnnEouTimeoutStatusQuery_Type()
)
cnnEouTimeoutStatusQuery.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouTimeoutStatusQuery.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouTimeoutStatusQuery.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouTimeoutStatusQuery.setDescription("The timeout period for the status query after revalidation.")
_CnnEouCriticalRecoveryDelay_Type = Unsigned32
_CnnEouCriticalRecoveryDelay_Object = MibScalar
cnnEouCriticalRecoveryDelay = _CnnEouCriticalRecoveryDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 14),
    _CnnEouCriticalRecoveryDelay_Type()
)
cnnEouCriticalRecoveryDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouCriticalRecoveryDelay.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouCriticalRecoveryDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cnnEouCriticalRecoveryDelay.setDescription("This object specifies the EOU critical recovery delay time for the device. A value of zero indicates that critical recovery delay feature is disabled.")
_CnnEouRevalidationEnabled_Type = TruthValue
_CnnEouRevalidationEnabled_Object = MibScalar
cnnEouRevalidationEnabled = _CnnEouRevalidationEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 1, 15),
    _CnnEouRevalidationEnabled_Type()
)
cnnEouRevalidationEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouRevalidationEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouRevalidationEnabled.setDescription("Indicates whether the EOU revalidation is globally enabled or disabled in the device.")
_CnnEouAuthorizeLists_ObjectIdentity = ObjectIdentity
cnnEouAuthorizeLists = _CnnEouAuthorizeLists_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2)
)
_CnnEouAuthIpTable_Object = MibTable
cnnEouAuthIpTable = _CnnEouAuthIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cnnEouAuthIpTable.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthIpTable.setDescription("A list of statically authorized IP devices in the system.")
_CnnEouAuthIpEntry_Object = MibTableRow
cnnEouAuthIpEntry = _CnnEouAuthIpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 1, 1)
)
cnnEouAuthIpEntry.setIndexNames(
    (0, "CISCO-NAC-NAD-MIB", "cnnEouAuthIpAddrType"),
    (0, "CISCO-NAC-NAD-MIB", "cnnEouAuthIpAddr"),
)
if mibBuilder.loadTexts:
    cnnEouAuthIpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthIpEntry.setDescription("An entry containing the associated policy information of the statically authorized IP device. An entry can be created, or deleted by using cnnEouAuthIpRowStatus. Each statically authorized IP device is associated with a policy. By creating, deleting or modifying an entry in this table, users can add, delete or modify a policy for a particular statically authorized IP device. In order to add the statically authorized IP device into exception-list and associate with the specific policy, user has to create an entry for the device.")
_CnnEouAuthIpAddrType_Type = InetAddressType
_CnnEouAuthIpAddrType_Object = MibTableColumn
cnnEouAuthIpAddrType = _CnnEouAuthIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 1, 1, 1),
    _CnnEouAuthIpAddrType_Type()
)
cnnEouAuthIpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnnEouAuthIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthIpAddrType.setDescription("The type of Internet address by which the statically authorized IP device is reachable.")


class _CnnEouAuthIpAddr_Type(InetAddress):
    """Custom type cnnEouAuthIpAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CnnEouAuthIpAddr_Type.__name__ = "InetAddress"
_CnnEouAuthIpAddr_Object = MibTableColumn
cnnEouAuthIpAddr = _CnnEouAuthIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 1, 1, 2),
    _CnnEouAuthIpAddr_Type()
)
cnnEouAuthIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnnEouAuthIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthIpAddr.setDescription("The Internet address for the statically authorized IP device. The type of this address is determined by the value of the cnnEouAuthIpAddrType object.")
_CnnEouAuthIpAddrMask_Type = InetAddressPrefixLength
_CnnEouAuthIpAddrMask_Object = MibTableColumn
cnnEouAuthIpAddrMask = _CnnEouAuthIpAddrMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 1, 1, 3),
    _CnnEouAuthIpAddrMask_Type()
)
cnnEouAuthIpAddrMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouAuthIpAddrMask.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthIpAddrMask.setDescription("Using 'inverse mask' to support IP wildcards. The mask used with the source IP address will specify what traffic is exempted from EAP validation. e.g. cnnEouAuthIpAddr: 10.0.0.0 cnnEouAuthIpAddrMask: 0.255.255.255 This exempts any IP in the subnet at 10.x.x.x from posture validation. cnnEouAuthIpAddr: 10.1.2.1 cnnEouAuthIpAddrMask: 0.0.0.0 This exempts host IP 10.1.2.1 from posture validation. cnnEouAuthIpAddr: 10.0.0.0 cnnEouAuthIpAddrMask: 255.255.255.255 Mask value of 255.255.255.255 will exempt ALL hosts from posture validation.")
_CnnEouAuthIpPolicy_Type = SnmpAdminString
_CnnEouAuthIpPolicy_Object = MibTableColumn
cnnEouAuthIpPolicy = _CnnEouAuthIpPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 1, 1, 4),
    _CnnEouAuthIpPolicy_Type()
)
cnnEouAuthIpPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouAuthIpPolicy.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthIpPolicy.setDescription("The policy associate with the statically authorized IP device. The policy needs to be present in the policy-database before an statically authorized IP device can be associated to it.")


class _CnnEouAuthIpStorageType_Type(StorageType):
    """Custom type cnnEouAuthIpStorageType based on StorageType"""
    defaultValue = 3


_CnnEouAuthIpStorageType_Type.__name__ = "StorageType"
_CnnEouAuthIpStorageType_Object = MibTableColumn
cnnEouAuthIpStorageType = _CnnEouAuthIpStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 1, 1, 5),
    _CnnEouAuthIpStorageType_Type()
)
cnnEouAuthIpStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouAuthIpStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthIpStorageType.setDescription("The storage type for this conceptual row.")
_CnnEouAuthIpRowStatus_Type = RowStatus
_CnnEouAuthIpRowStatus_Object = MibTableColumn
cnnEouAuthIpRowStatus = _CnnEouAuthIpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 1, 1, 6),
    _CnnEouAuthIpRowStatus_Type()
)
cnnEouAuthIpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouAuthIpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthIpRowStatus.setDescription("The status of this conceptual row. To create an entry, users set the value of this object to 'createAndGo'. The transition from 'active' to 'notInService' may not be supported. A row may be deleted by setting the RowStatus to 'destroy'. Once a row becomes active, values within the row cannot be modified, except by deleting and re-creating the row.")
_CnnEouAuthMacTable_Object = MibTable
cnnEouAuthMacTable = _CnnEouAuthMacTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cnnEouAuthMacTable.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthMacTable.setDescription("A list of static authorized devices identified by MAC address.")
_CnnEouAuthMacEntry_Object = MibTableRow
cnnEouAuthMacEntry = _CnnEouAuthMacEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 2, 1)
)
cnnEouAuthMacEntry.setIndexNames(
    (0, "CISCO-NAC-NAD-MIB", "cnnEouAuthMacAddr"),
)
if mibBuilder.loadTexts:
    cnnEouAuthMacEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthMacEntry.setDescription("An entry containing the associated policy information of the statically authorized device identified by MAC address. The entry is created, and deleted by using cnnEouAuthMacRowStatus.")
_CnnEouAuthMacAddr_Type = MacAddress
_CnnEouAuthMacAddr_Object = MibTableColumn
cnnEouAuthMacAddr = _CnnEouAuthMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 2, 1, 1),
    _CnnEouAuthMacAddr_Type()
)
cnnEouAuthMacAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnnEouAuthMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthMacAddr.setDescription("The MAC address of the static authorized device.")
_CnnEouAuthMacAddrMask_Type = MacAddress
_CnnEouAuthMacAddrMask_Object = MibTableColumn
cnnEouAuthMacAddrMask = _CnnEouAuthMacAddrMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 2, 1, 2),
    _CnnEouAuthMacAddrMask_Type()
)
cnnEouAuthMacAddrMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouAuthMacAddrMask.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthMacAddrMask.setDescription("Using 'inverse mask' support MAC wildcards. The mask used with the source MAC address will specify what traffic is exempted from EAP validation. e.g. cnnEouAuthMacAddr: 00:0d:bc:ef:eb:bd cnnEouAuthMacAddrMask: 00:00:ff:ff:ff:ff This exempts any MAC in the range 00:0d:00:00:00:00 from posture validation. cnnEouAuthMacAddr: 00:0d:bc:ef:eb:bd cnnEouAuthMacAddrMask: 00:00:00:00:00:00 This exempts specific MAC 00:0d:bc:ef:eb:bd from posture validation. cnnEouAuthMacAddr: 00:0d:bc:ef:eb:bd cnnEouAuthMacAddrMask: ff:ff:ff:ff:ff:ff This exempts all MAC address from posture validation.")
_CnnEouAuthMacPolicy_Type = SnmpAdminString
_CnnEouAuthMacPolicy_Object = MibTableColumn
cnnEouAuthMacPolicy = _CnnEouAuthMacPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 2, 1, 3),
    _CnnEouAuthMacPolicy_Type()
)
cnnEouAuthMacPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouAuthMacPolicy.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthMacPolicy.setDescription("The policy associate with the statically authorized device identified by MAC address. The policy needs to be present in the policy-database before an device can be associated to it.")


class _CnnEouAuthMacStorageType_Type(StorageType):
    """Custom type cnnEouAuthMacStorageType based on StorageType"""
    defaultValue = 3


_CnnEouAuthMacStorageType_Type.__name__ = "StorageType"
_CnnEouAuthMacStorageType_Object = MibTableColumn
cnnEouAuthMacStorageType = _CnnEouAuthMacStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 2, 1, 4),
    _CnnEouAuthMacStorageType_Type()
)
cnnEouAuthMacStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouAuthMacStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthMacStorageType.setDescription("The storage type for this conceptual row.")
_CnnEouAuthMacRowStatus_Type = RowStatus
_CnnEouAuthMacRowStatus_Object = MibTableColumn
cnnEouAuthMacRowStatus = _CnnEouAuthMacRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 2, 1, 5),
    _CnnEouAuthMacRowStatus_Type()
)
cnnEouAuthMacRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouAuthMacRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthMacRowStatus.setDescription("The status of this conceptual row. To create an entry, users set the value of this object to 'createAndGo'. The transition from 'active' to 'notInService' may not be supported. A row may be deleted by setting the RowStatus to 'destroy'. Once a row becomes active, values within the row cannot be modified, except by deleting and re-creating the row.")
_CnnEouAuthDeviceTypeTable_Object = MibTable
cnnEouAuthDeviceTypeTable = _CnnEouAuthDeviceTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cnnEouAuthDeviceTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthDeviceTypeTable.setDescription("A list of static authorized devices indexed by device type.")
_CnnEouAuthDeviceTypeEntry_Object = MibTableRow
cnnEouAuthDeviceTypeEntry = _CnnEouAuthDeviceTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 3, 1)
)
cnnEouAuthDeviceTypeEntry.setIndexNames(
    (0, "CISCO-NAC-NAD-MIB", "cnnEouAuthDeviceType"),
)
if mibBuilder.loadTexts:
    cnnEouAuthDeviceTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthDeviceTypeEntry.setDescription("An entry containing the information of the static authorized device indexed by device type.")
_CnnEouAuthDeviceType_Type = CnnEouDeviceType
_CnnEouAuthDeviceType_Object = MibTableColumn
cnnEouAuthDeviceType = _CnnEouAuthDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 3, 1, 1),
    _CnnEouAuthDeviceType_Type()
)
cnnEouAuthDeviceType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnnEouAuthDeviceType.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthDeviceType.setDescription("The static authorize device type.")


class _CnnEouAuthDeviceTypeStorageType_Type(StorageType):
    """Custom type cnnEouAuthDeviceTypeStorageType based on StorageType"""
    defaultValue = 3


_CnnEouAuthDeviceTypeStorageType_Type.__name__ = "StorageType"
_CnnEouAuthDeviceTypeStorageType_Object = MibTableColumn
cnnEouAuthDeviceTypeStorageType = _CnnEouAuthDeviceTypeStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 3, 1, 2),
    _CnnEouAuthDeviceTypeStorageType_Type()
)
cnnEouAuthDeviceTypeStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouAuthDeviceTypeStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthDeviceTypeStorageType.setDescription("The storage type for this conceptual row.")
_CnnEouAuthDeviceTypeRowStatus_Type = RowStatus
_CnnEouAuthDeviceTypeRowStatus_Object = MibTableColumn
cnnEouAuthDeviceTypeRowStatus = _CnnEouAuthDeviceTypeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 2, 3, 1, 3),
    _CnnEouAuthDeviceTypeRowStatus_Type()
)
cnnEouAuthDeviceTypeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouAuthDeviceTypeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouAuthDeviceTypeRowStatus.setDescription("This object is used to create or delete an entry in the cnnEouAuthDeviceTypeTable. A row may be created using the 'CreateAndGo' option. A row may be deleted by setting the RowStatus to 'destroy'. Once a row becomes active, values within the row cannot be modified, except by deleting and re-creating the row.")
_CnnEouIfMIBObjects_ObjectIdentity = ObjectIdentity
cnnEouIfMIBObjects = _CnnEouIfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3)
)
_CnnEouIfConfigTable_Object = MibTable
cnnEouIfConfigTable = _CnnEouIfConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cnnEouIfConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfConfigTable.setDescription("A list of EOU configurations for the EOU capable interfaces.")
_CnnEouIfConfigEntry_Object = MibTableRow
cnnEouIfConfigEntry = _CnnEouIfConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1)
)
cnnEouIfConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cnnEouIfConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfConfigEntry.setDescription("An entry containing the EOU configuration information for a particular EOU capable interface.")


class _CnnEouIfAdminStatus_Type(Integer32):
    """Custom type cnnEouIfAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("auto", 1),
          ("disabled", 2),
          ("bypass", 3))
    )


_CnnEouIfAdminStatus_Type.__name__ = "Integer32"
_CnnEouIfAdminStatus_Object = MibTableColumn
cnnEouIfAdminStatus = _CnnEouIfAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 1),
    _CnnEouIfAdminStatus_Type()
)
cnnEouIfAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfAdminStatus.setDescription("Setting this object to 'auto' means the Posture Validation via EOU ability at this interface would be enabled if a end point device is found. If the value of this object is 'disabled' then the interface will act as it would if it had no posture validation via EOU ability. Setting this object to 'bypass' allows the host connected to this interface this interface to bypass the Posture Validation and directly download the host network access policy from AAA server.")
_CnnEouIfMaxRetry_Type = Integer32
_CnnEouIfMaxRetry_Object = MibTableColumn
cnnEouIfMaxRetry = _CnnEouIfMaxRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 2),
    _CnnEouIfMaxRetry_Type()
)
cnnEouIfMaxRetry.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfMaxRetry.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfMaxRetry.setDescription("The maximum number of retry by EOU for this interface.")


class _CnnEouIfValidateAction_Type(Integer32):
    """Custom type cnnEouIfValidateAction based on Integer32"""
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
        *(("none", 1),
          ("initialize", 2),
          ("revalidate", 3),
          ("noRevalidate", 4))
    )


_CnnEouIfValidateAction_Type.__name__ = "Integer32"
_CnnEouIfValidateAction_Object = MibTableColumn
cnnEouIfValidateAction = _CnnEouIfValidateAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 3),
    _CnnEouIfValidateAction_Type()
)
cnnEouIfValidateAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfValidateAction.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfValidateAction.setDescription("An EOU validate action to the devices associated with the interface. This object always has the value 'none' when read. none(1) no operation is performed. initialize(2) Manually initiates reauthentication of all the endpoint devices associated with the interface. revalidate(3) Revalidate EOU posture credentials of the devices associated with a specify interface. noRevalidate(4) Disable the revalidation of all the device associated with the interface.")


class _CnnEouIfTimeoutGlobalConfig_Type(Bits):
    """Custom type cnnEouIfTimeoutGlobalConfig based on Bits"""
    namedValues = NamedValues(
        *(("aaa", 0),
          ("holdPeriod", 1),
          ("retransmit", 2),
          ("revalidation", 3),
          ("statusQuery", 4),
          ("maxRetry", 5),
          ("clientless", 6),
          ("ipStationId", 7))
    )

_CnnEouIfTimeoutGlobalConfig_Type.__name__ = "Bits"
_CnnEouIfTimeoutGlobalConfig_Object = MibTableColumn
cnnEouIfTimeoutGlobalConfig = _CnnEouIfTimeoutGlobalConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 4),
    _CnnEouIfTimeoutGlobalConfig_Type()
)
cnnEouIfTimeoutGlobalConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutGlobalConfig.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutGlobalConfig.setDescription("This object indicates whether the timeout configurations on this interface are based on the corresponding global timeout configurations or not. aaa(0) If this bit is set, the value of cnnEouIfTimeoutAAA is based on the value of cnnEouTimeoutAAA. holdPeriod(1) If this bit is set, the value of cnnEouIfTimeoutHoldPeriod is based on the value of cnnEouTimeoutHoldPeriod. retransmit(2) If this bit is set, the value of cnnEouIfTimeoutRetransmit is based on the value of cnnEouTimeoutRetransmit. revalidation(3) If this bit is set, the value of cnnEouIfTimeoutRevalidation is based on the value of cnnEouTimeoutRevalidation. statusQuery(4) If this bit is set, the value of cnnEouIfTimeoutStatusQuery is based on the value of cnnEouTimeoutStatusQuery. maxRetry(5) If this bit is set, the value of cnnEouIfMaxRetry is based on the value of cnnEouMaxRetry. clientless(6) If this bit is set, the value of cnnEouIfAllowClientless is based on the value of cnnEouAllowClientless. ipStationId(7) If this bit is set, the value of cnnEouIfAllowIpStationId is based on the value of cnnEouAllowIpStationId. If a bit is not set, the value of the corresponding object in the same conceptual row is not based on its corresponding global object. If users configure object which is covered by cnnEouIfTimeoutGlobalConfig in the same conceptual row while the corresponding bit is set, the corresponding bit will be unset in order to reflect that such configuration is not from its corresponding global object.")
_CnnEouIfTimeoutAAA_Type = Unsigned32
_CnnEouIfTimeoutAAA_Object = MibTableColumn
cnnEouIfTimeoutAAA = _CnnEouIfTimeoutAAA_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 5),
    _CnnEouIfTimeoutAAA_Type()
)
cnnEouIfTimeoutAAA.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutAAA.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutAAA.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutAAA.setDescription("The timeout period used by EOU for the AAA server connection on this interface.")
_CnnEouIfTimeoutHoldPeriod_Type = Unsigned32
_CnnEouIfTimeoutHoldPeriod_Object = MibTableColumn
cnnEouIfTimeoutHoldPeriod = _CnnEouIfTimeoutHoldPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 6),
    _CnnEouIfTimeoutHoldPeriod_Type()
)
cnnEouIfTimeoutHoldPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutHoldPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutHoldPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutHoldPeriod.setDescription("The hold period of this interface. The hold period is the length of the time that can elapse before the client session entries are purged from the system due to client inactivity.")
_CnnEouIfTimeoutRetransmit_Type = Unsigned32
_CnnEouIfTimeoutRetransmit_Object = MibTableColumn
cnnEouIfTimeoutRetransmit = _CnnEouIfTimeoutRetransmit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 7),
    _CnnEouIfTimeoutRetransmit_Type()
)
cnnEouIfTimeoutRetransmit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutRetransmit.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutRetransmit.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutRetransmit.setDescription("The timeout period for the EOU message retransmitted at this interface.")
_CnnEouIfTimeoutRevalidation_Type = Unsigned32
_CnnEouIfTimeoutRevalidation_Object = MibTableColumn
cnnEouIfTimeoutRevalidation = _CnnEouIfTimeoutRevalidation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 8),
    _CnnEouIfTimeoutRevalidation_Type()
)
cnnEouIfTimeoutRevalidation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutRevalidation.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutRevalidation.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutRevalidation.setDescription("The timeout period for the revalidation at this interface. Setting this object to 0 will disable periodic revalidation on this device.")
_CnnEouIfTimeoutStatusQuery_Type = Unsigned32
_CnnEouIfTimeoutStatusQuery_Object = MibTableColumn
cnnEouIfTimeoutStatusQuery = _CnnEouIfTimeoutStatusQuery_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 9),
    _CnnEouIfTimeoutStatusQuery_Type()
)
cnnEouIfTimeoutStatusQuery.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutStatusQuery.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutStatusQuery.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouIfTimeoutStatusQuery.setDescription("The timeout period for the status query after revalidation at this interface.")
_CnnEouIfAaaFailPolicy_Type = CpgPolicyNameOrEmpty
_CnnEouIfAaaFailPolicy_Object = MibTableColumn
cnnEouIfAaaFailPolicy = _CnnEouIfAaaFailPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 10),
    _CnnEouIfAaaFailPolicy_Type()
)
cnnEouIfAaaFailPolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfAaaFailPolicy.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfAaaFailPolicy.setDescription("Specified the name of the policy template to be applied when cnnEouHostResultState is 'aaaFail'. The specified policy name must exist in cpgPolicyTable if it is not empty string.")
_CnnEouIfAllowClientless_Type = TruthValue
_CnnEouIfAllowClientless_Object = MibTableColumn
cnnEouIfAllowClientless = _CnnEouIfAllowClientless_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 11),
    _CnnEouIfAllowClientless_Type()
)
cnnEouIfAllowClientless.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfAllowClientless.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfAllowClientless.setDescription("This object specifies whether to allow authentication of clientless hosts (system that does not run Cisco Trust Agent) on the interface.")
_CnnEouIfAllowIpStationId_Type = TruthValue
_CnnEouIfAllowIpStationId_Object = MibTableColumn
cnnEouIfAllowIpStationId = _CnnEouIfAllowIpStationId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 3, 1, 1, 12),
    _CnnEouIfAllowIpStationId_Type()
)
cnnEouIfAllowIpStationId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfAllowIpStationId.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfAllowIpStationId.setDescription("This object specifies whether to send the host IP address in the calling station ID field of RADIUS request for hosts on the interface.")
_CnnEouHostMIBObjects_ObjectIdentity = ObjectIdentity
cnnEouHostMIBObjects = _CnnEouHostMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4)
)


class _CnnEouHostValidateAction_Type(Integer32):
    """Custom type cnnEouHostValidateAction based on Integer32"""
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
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("initializeAll", 2),
          ("initializeAuthClientless", 3),
          ("initializeAuthEap", 4),
          ("initializeAuthStatic", 5),
          ("initializeIp", 6),
          ("initializeMac", 7),
          ("initializePostureToken", 8),
          ("revalidateAll", 9),
          ("revalidateAuthClientless", 10),
          ("revalidateAuthEap", 11),
          ("revalidateAuthStatic", 12),
          ("revalidateIp", 13),
          ("revalidateMac", 14),
          ("revalidatePostureToken", 15),
          ("noRevalidateAll", 16),
          ("noRevalidateAuthClientless", 17),
          ("noRevalidateAuthEap", 18),
          ("noRevalidateAuthStatic", 19),
          ("noRevalidateIp", 20),
          ("noRevalidateMac", 21),
          ("noRevalidatePostureToken", 22),
          ("initializePostureTokenStr", 23),
          ("revalidatePostureTokenStr", 24),
          ("noRevalidatePostureTokenStr", 25))
    )


_CnnEouHostValidateAction_Type.__name__ = "Integer32"
_CnnEouHostValidateAction_Object = MibScalar
cnnEouHostValidateAction = _CnnEouHostValidateAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 1),
    _CnnEouHostValidateAction_Type()
)
cnnEouHostValidateAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouHostValidateAction.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostValidateAction.setDescription("An EOU validate action to the devices. Initialize: When a device is initialized, all previous state information about that host is deleted and the admission control process for that host will start with no state. Revalidate: When a host is revalidated, state information about that host is retained so that the host still has its' normal access during the revalidation process. This object always has the value 'none' when read. none(1) - no operation is performed. initializeAll(2) - to manually initiates reauthentication of all endpoint devices on the system. initializeAuthClientless(3) - to manually initiates reauthentication of all clientless endpoint devices. initializeAuthEap(4) - to manually initiates reauthentication of all the endpoint devices authorized by Extensive Authentication Protocol. initializeAuthStatic(5) - to manually initiates reauthentication of all the statically authorized endpoint devices. initializeIp(6) - to manually initiates reauthentication of a specific IP device. The value in cnnEouHostValidateIpAddrType and cnnEouHostValidateIpAddr are used by this operation. initializeMac(7) - to manually initiates reauthentication of the endpoint device identified by MAC address. The value in cnnEouHostValidateMacAddr is used by this operation. initializePostureToken(8) - to manually initiates reauthentication of the endpoint device(s) with a specify posture token assigned. The value in cnnEouHostValidatePostureToken is used by this operation. This enumerated integer is deprecated and replaced by initializePostureTokenStr. revalidateAll(9) - to revalidate EOU posture credentials of all devices on the system. revalidateAuthClientless(10) - to revalidate EOU posture credentials of all clientless devices on the system. revalidateAuthEap(11) - to revalidate EOU posture credentials of the devices authorized by EAP on the system. revalidateAuthStatic(12) - to revalidate EOU posture credentials of all statically authorized devices on the system. revalidateIp(13) - to revalidates EOU posture credentials of a specific IP device. The value in cnnEouHostValidateIpAddrType and cnnEouHostValidateIpAddr are used by this operation. revalidateMac(14) - to revalidates EOU posture credentials of a specific device identified by MAC address. The value in cnnEouHostValidateMacAddr is used by this operation. revalidatePostureToken(15) - to enable revalidates EOU posture credentials of the devices with the specific posture token assigned. The value in cnnEouHostValidatePostureToken is used by this operation. This enumerated integer is deprecated and replaced by revalidatePostureTokenStr. noRevalidateAll(16) - to disable revalidation of all devices on the system. noRevalidateAuthClientless(17) - to disable the revalidation of all clientless devices on the system. noRevalidateAuthEap(18) - to disable the revalidation of all devices authorized by EAP on the system. noRevalidateAuthStatic(19) - to disable the revalidation of all statically authorized devices on the system. noRevalidateIp(20) - to disable the revalidation of the specific IP device. The value in cnnEouHostValidateIpAddrType and cnnEouHostValidateIpAddr are used by this operation. noRevalidateMac(21) - to disable the revalidation of the specific device identified by MAC address. The value in cnnEouHostValidateMacAddr is used by this operation. noRevalidatePostureToken(22) - to disable the revalidation of all device with the specific posture token assigned. The value in cnnEouHostValidatePostureToken is used by this operation. This enumerated integer is deprecated and replaced by noRevalidatePostureTokenStr. initializePostureTokenStr(23) - to manually initiates reauthentication of the endpoint device(s) with a specify posture token assigned. The value in cnnEouHostValidatePostureTokenStr is used by this operation. revalidatePostureTokenStr(24) - to enable revalidates EOU posture credentials of the devices with the specific posture token assigned. The value in cnnEouHostValidatePostureTokenStr is used by this operation. noRevalidatePostureTokenStr(25) - to disable the revalidation of all device with the specific posture token assigned. The value in cnnEouHostValidatePostureTokenStr is used by this operation.")
_CnnEouHostValidateIpAddrType_Type = InetAddressType
_CnnEouHostValidateIpAddrType_Object = MibScalar
cnnEouHostValidateIpAddrType = _CnnEouHostValidateIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 2),
    _CnnEouHostValidateIpAddrType_Type()
)
cnnEouHostValidateIpAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouHostValidateIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostValidateIpAddrType.setDescription("The type of Internet address for a detected host.")
_CnnEouHostValidateIpAddr_Type = InetAddress
_CnnEouHostValidateIpAddr_Object = MibScalar
cnnEouHostValidateIpAddr = _CnnEouHostValidateIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 3),
    _CnnEouHostValidateIpAddr_Type()
)
cnnEouHostValidateIpAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouHostValidateIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostValidateIpAddr.setDescription("The Internet address for a detected host. The type of this address is determined by the value of the cnnEouHostValidateIpAddrType.")
_CnnEouHostValidateMacAddr_Type = MacAddress
_CnnEouHostValidateMacAddr_Object = MibScalar
cnnEouHostValidateMacAddr = _CnnEouHostValidateMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 4),
    _CnnEouHostValidateMacAddr_Type()
)
cnnEouHostValidateMacAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouHostValidateMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostValidateMacAddr.setDescription("The Mac address for a detected host.")
_CnnEouHostValidatePostureToken_Type = CnnEouPostureToken
_CnnEouHostValidatePostureToken_Object = MibScalar
cnnEouHostValidatePostureToken = _CnnEouHostValidatePostureToken_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 5),
    _CnnEouHostValidatePostureToken_Type()
)
cnnEouHostValidatePostureToken.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouHostValidatePostureToken.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnnEouHostValidatePostureToken.setDescription("Type of posture token for a detected host. This object is deprecated and replaced by cnnEouHostValidatePostureTokenStr.")
_CnnEouHostMaxQueries_Type = Unsigned32
_CnnEouHostMaxQueries_Object = MibScalar
cnnEouHostMaxQueries = _CnnEouHostMaxQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 6),
    _CnnEouHostMaxQueries_Type()
)
cnnEouHostMaxQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostMaxQueries.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostMaxQueries.setDescription("Maximum number of query entries allowed to be outstanding at any time, in the cnnEouHostQueryTable.")
_CnnEouHostQueryTable_Object = MibTable
cnnEouHostQueryTable = _CnnEouHostQueryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7)
)
if mibBuilder.loadTexts:
    cnnEouHostQueryTable.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryTable.setDescription("A control table used to query the client host by specifying retrieval criteria for the EOU information. Each row instance in the table represents a query with its parameters. The resulting data for each instance of a query in this table is returned in the cnnHostQueryResultTable. The maximum number of entries (rows) in this table cannot exceed the value of cnnEouHostMaxQueries object.")
_CnnEouHostQueryEntry_Object = MibTableRow
cnnEouHostQueryEntry = _CnnEouHostQueryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1)
)
cnnEouHostQueryEntry.setIndexNames(
    (0, "CISCO-NAC-NAD-MIB", "cnnEouHostQueryIndex"),
)
if mibBuilder.loadTexts:
    cnnEouHostQueryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryEntry.setDescription("A conceptual row of the cnnEouHostQueryTable used to setup retrieval criteria to search for the EOU hosts on the system. The actual search is started by setting the value of cnnEouHostQueryStatus to 'active'. Once a row becomes active, values within the row cannot be modified, except by deleting and re-creating the row.")
_CnnEouHostQueryIndex_Type = Unsigned32
_CnnEouHostQueryIndex_Object = MibTableColumn
cnnEouHostQueryIndex = _CnnEouHostQueryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 1),
    _CnnEouHostQueryIndex_Type()
)
cnnEouHostQueryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnnEouHostQueryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryIndex.setDescription("An arbitrary integer in the range of 1 to cnnEouHostMaxQueries to identify this control query.")


class _CnnEouHostQueryMask_Type(Integer32):
    """Custom type cnnEouHostQueryMask based on Integer32"""
    defaultValue = 8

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
        *(("authenClientless", 1),
          ("authenEap", 2),
          ("authenStatic", 3),
          ("interface", 4),
          ("ip", 5),
          ("mac", 6),
          ("postureToken", 7),
          ("all", 8),
          ("postureTokenString", 9))
    )


_CnnEouHostQueryMask_Type.__name__ = "Integer32"
_CnnEouHostQueryMask_Object = MibTableColumn
cnnEouHostQueryMask = _CnnEouHostQueryMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 2),
    _CnnEouHostQueryMask_Type()
)
cnnEouHostQueryMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouHostQueryMask.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryMask.setDescription("Setting each value causes the appropriate action: authenClientless(1) - causes the creation of row(s) in the cnnHostQueryResultTable corresponding to the current EOU information for the clientless host(s) on the system. authenEap(2) - causes the creation of row(s) in the cnnHostQueryResultTable corresponding to the current EOU information for the hosts authorized by EAP on the system. authenStatic(3) - causes the creation of row(s) in the cnnHostQueryResultTable corresponding to the current EOU information for the statically authorized hosts on the system. interface(4) - causes the creation of row(s) in the cnnHostQueryResultTable corresponding to the current EOU information for the endpoint devices connected to the interface specified in cnnEouHostQueryInterface. ip(5) - causes the creation of row(s) in the cnnHostQueryResultTable corresponding to the current EOU information for the IP hosts specified in cnnEouHostQueryIpAddrType and cnnEouHostQueryIpAddr. mac(6) - causes the creation of row(s) in the cnnHostQueryResultTable corresponding to the current EOU information for the hosts matching the mac address specified in cnnEouHostQueryMacAddr. postureToken(7) - causes the creation of row(s) in the cnnHostQueryResultTable corresponding to the current EOU information for the hosts assigned posture token specified in cnnEouHostQueryPostureToken. This enumerated integer is deprecated and replaced by postureTokenString. all(8) - returns all rows corresponding to all the detected hosts in the system. postureTokenString(9) - causes the creation of row(s) in the cnnHostQueryResultTable corresponding to the current EOU information for the hosts assigned posture token string specified in cnnEouHostQueryPostureTokenStr.")


class _CnnEouHostQueryInterface_Type(InterfaceIndexOrZero):
    """Custom type cnnEouHostQueryInterface based on InterfaceIndexOrZero"""
    defaultValue = 0


_CnnEouHostQueryInterface_Type.__name__ = "InterfaceIndexOrZero"
_CnnEouHostQueryInterface_Object = MibTableColumn
cnnEouHostQueryInterface = _CnnEouHostQueryInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 3),
    _CnnEouHostQueryInterface_Type()
)
cnnEouHostQueryInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouHostQueryInterface.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryInterface.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    cnnEouHostQueryInterface.setDescription("An index value that uniquely identifies an interface where the end point device is connected. The interface identified by a particular value of this index is the same interface as identified by the same value of ifIndex.")


class _CnnEouHostQueryIpAddrType_Type(InetAddressType):
    """Custom type cnnEouHostQueryIpAddrType based on InetAddressType"""
    defaultValue = 1


_CnnEouHostQueryIpAddrType_Type.__name__ = "InetAddressType"
_CnnEouHostQueryIpAddrType_Object = MibTableColumn
cnnEouHostQueryIpAddrType = _CnnEouHostQueryIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 4),
    _CnnEouHostQueryIpAddrType_Type()
)
cnnEouHostQueryIpAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouHostQueryIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryIpAddrType.setDescription("The internet address type for the queried host.")


class _CnnEouHostQueryIpAddr_Type(InetAddress):
    """Custom type cnnEouHostQueryIpAddr based on InetAddress"""
    defaultHexValue = "00000000"


_CnnEouHostQueryIpAddr_Type.__name__ = "InetAddress"
_CnnEouHostQueryIpAddr_Object = MibTableColumn
cnnEouHostQueryIpAddr = _CnnEouHostQueryIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 5),
    _CnnEouHostQueryIpAddr_Type()
)
cnnEouHostQueryIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouHostQueryIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryIpAddr.setDescription("The Internet address for the queried host. The type of this address is determined by the value of the cnnEouHostQueryIpAddrType. If the 'ip' option of cnnEouHostQueryMask is selected, an appropriate IP address type is assigned to cnnEouHostQueryIpAddrType, and an appropriate IP address is assigned to cnnEouHostQueryIpAddr then only the IP host with the specified address will be containing in the result table.")


class _CnnEouHostQueryMacAddr_Type(MacAddress):
    """Custom type cnnEouHostQueryMacAddr based on MacAddress"""
    defaultHexValue = "000000000000"


_CnnEouHostQueryMacAddr_Type.__name__ = "MacAddress"
_CnnEouHostQueryMacAddr_Object = MibTableColumn
cnnEouHostQueryMacAddr = _CnnEouHostQueryMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 6),
    _CnnEouHostQueryMacAddr_Type()
)
cnnEouHostQueryMacAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouHostQueryMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryMacAddr.setDescription("The Mac address for the queried host. If the 'mac' option of cnnEouHostQueryMask is selected, an appropriate MAC address is assigned to this object then only the host with the specified MAC address will be containing in the result table.")


class _CnnEouHostQueryPostureToken_Type(CnnEouPostureToken):
    """Custom type cnnEouHostQueryPostureToken based on CnnEouPostureToken"""
    defaultValue = 2


_CnnEouHostQueryPostureToken_Type.__name__ = "CnnEouPostureToken"
_CnnEouHostQueryPostureToken_Object = MibTableColumn
cnnEouHostQueryPostureToken = _CnnEouHostQueryPostureToken_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 7),
    _CnnEouHostQueryPostureToken_Type()
)
cnnEouHostQueryPostureToken.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouHostQueryPostureToken.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnnEouHostQueryPostureToken.setDescription("The assigned posture token for the queried host. If the 'postureToken' option of cnnEouHostQueryMask is selected, an appropriate posture token is assigned to this object then only the host with the specified posture token will be containing in the result table. This object is deprecated and replaced by cnnEouHostQueryPostureTokenStr.")
_CnnEouHostQuerySkipNHosts_Type = Unsigned32
_CnnEouHostQuerySkipNHosts_Object = MibTableColumn
cnnEouHostQuerySkipNHosts = _CnnEouHostQuerySkipNHosts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 8),
    _CnnEouHostQuerySkipNHosts_Type()
)
cnnEouHostQuerySkipNHosts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouHostQuerySkipNHosts.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQuerySkipNHosts.setDescription("The number of searched detected hosts to be skipped before storing any host in cnnEouHostResultTable. This object can be used along with cnnEouHostQueryTotalHosts object to skip previously found hosts by setting the variable equal to the number of the associated rows in cnnEouHostResultTable, and only query the remaining hosts in the table. Note that due to the dynamical nature of the EOU, the queried hosts may be missed or repeated by setting this object.")
_CnnEouHostQueryMaxResultRows_Type = Unsigned32
_CnnEouHostQueryMaxResultRows_Object = MibTableColumn
cnnEouHostQueryMaxResultRows = _CnnEouHostQueryMaxResultRows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 9),
    _CnnEouHostQueryMaxResultRows_Type()
)
cnnEouHostQueryMaxResultRows.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouHostQueryMaxResultRows.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryMaxResultRows.setDescription("This is the maximum number of rows in the cnnEouHostResultTable, resulting from this query. A value of zero (0) indicates no limit rows in cnnEouHostResultTable, resulting from this query.")


class _CnnEouHostQueryTotalHosts_Type(Integer32):
    """Custom type cnnEouHostQueryTotalHosts based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CnnEouHostQueryTotalHosts_Type.__name__ = "Integer32"
_CnnEouHostQueryTotalHosts_Object = MibTableColumn
cnnEouHostQueryTotalHosts = _CnnEouHostQueryTotalHosts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 10),
    _CnnEouHostQueryTotalHosts_Type()
)
cnnEouHostQueryTotalHosts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostQueryTotalHosts.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryTotalHosts.setDescription("Indicating the total number of the hosts matching the query criterion. -1 - Either the query has not been started or the agent is still processing this query instance. It is the default value when the row is instantiated. 0..2147483647 - The search has ended and this is the number of host matching the query criterion.")


class _CnnEouHostQueryRows_Type(Integer32):
    """Custom type cnnEouHostQueryRows based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CnnEouHostQueryRows_Type.__name__ = "Integer32"
_CnnEouHostQueryRows_Object = MibTableColumn
cnnEouHostQueryRows = _CnnEouHostQueryRows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 11),
    _CnnEouHostQueryRows_Type()
)
cnnEouHostQueryRows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostQueryRows.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryRows.setDescription("Indicating the status of the query by following values: -1 - Either the query has not been started or the agent is still processing this query instance. It is the default value when the row is instantiated. 0..2147483647 - The search has ended and this is the number of rows in the cnnEouHostResultTable, resulting from this query.")
_CnnEouHostQueryCreateTime_Type = TimeStamp
_CnnEouHostQueryCreateTime_Object = MibTableColumn
cnnEouHostQueryCreateTime = _CnnEouHostQueryCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 12),
    _CnnEouHostQueryCreateTime_Type()
)
cnnEouHostQueryCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostQueryCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryCreateTime.setDescription("Time when this query was last set to active.")
_CnnEouHostQueryStatus_Type = RowStatus
_CnnEouHostQueryStatus_Object = MibTableColumn
cnnEouHostQueryStatus = _CnnEouHostQueryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 13),
    _CnnEouHostQueryStatus_Type()
)
cnnEouHostQueryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouHostQueryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryStatus.setDescription("The status object used to manage rows in this table. When set to 'createAndGo', the query is initiated. The completion of the query is indicated by the value of cnnEouHostQueryRows as soon as it becomes greater than or equal to 0. Once a row becomes active, values within the row cannot be modified, except by deleting and re-creating it.")
_CnnEouHostQueryPostureTokenStr_Type = CnnEouPostureTokenString
_CnnEouHostQueryPostureTokenStr_Object = MibTableColumn
cnnEouHostQueryPostureTokenStr = _CnnEouHostQueryPostureTokenStr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 7, 1, 14),
    _CnnEouHostQueryPostureTokenStr_Type()
)
cnnEouHostQueryPostureTokenStr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnnEouHostQueryPostureTokenStr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostQueryPostureTokenStr.setDescription("The assigned posture token string for the queried host. If the 'postureTokenString' option of cnnEouHostQueryMask is selected, an appropriate posture token string is assigned to this object then only the host with the specified posture token string will be containing in the result table.")
_CnnEouHostResultTable_Object = MibTable
cnnEouHostResultTable = _CnnEouHostResultTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8)
)
if mibBuilder.loadTexts:
    cnnEouHostResultTable.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultTable.setDescription("A table containing current detected host information corresponding to all the completed queries set up in the cnnEouHostQueryTable, that were detected in the device. The query result will not become available until the current search completes.")
_CnnEouHostResultEntry_Object = MibTableRow
cnnEouHostResultEntry = _CnnEouHostResultEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1)
)
cnnEouHostResultEntry.setIndexNames(
    (0, "CISCO-NAC-NAD-MIB", "cnnEouHostQueryIndex"),
    (0, "CISCO-NAC-NAD-MIB", "cnnEouHostResultIndex"),
)
if mibBuilder.loadTexts:
    cnnEouHostResultEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultEntry.setDescription("A conceptual row of cnnEouHostResultTable, containing posture validation information of an detected host that matches the search criteria set in the corresponding row of cnnEouHostQueryTable.")
_CnnEouHostResultIndex_Type = Unsigned32
_CnnEouHostResultIndex_Object = MibTableColumn
cnnEouHostResultIndex = _CnnEouHostResultIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 1),
    _CnnEouHostResultIndex_Type()
)
cnnEouHostResultIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnnEouHostResultIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultIndex.setDescription("A number which uniquely identifies a result entry matching a particular query.")
_CnnEouHostResultAssocIf_Type = InterfaceIndex
_CnnEouHostResultAssocIf_Object = MibTableColumn
cnnEouHostResultAssocIf = _CnnEouHostResultAssocIf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 2),
    _CnnEouHostResultAssocIf_Type()
)
cnnEouHostResultAssocIf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultAssocIf.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultAssocIf.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    cnnEouHostResultAssocIf.setDescription("An index value that uniquely identifies an interface where the end point device is currently connected. The interface identified by a particular value of this index is the same interface as identified by the same value of ifIndex.")
_CnnEouHostResultIpAddrType_Type = InetAddressType
_CnnEouHostResultIpAddrType_Object = MibTableColumn
cnnEouHostResultIpAddrType = _CnnEouHostResultIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 3),
    _CnnEouHostResultIpAddrType_Type()
)
cnnEouHostResultIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultIpAddrType.setDescription("The type of Internet address by which the detected host is reachable.")
_CnnEouHostResultIpAddr_Type = InetAddress
_CnnEouHostResultIpAddr_Object = MibTableColumn
cnnEouHostResultIpAddr = _CnnEouHostResultIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 4),
    _CnnEouHostResultIpAddr_Type()
)
cnnEouHostResultIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultIpAddr.setDescription("The internet address for the detected host. The type of this address is determined by the value of the cnnEouHostResultIpAddrType object.")
_CnnEouHostResultMacAddr_Type = MacAddress
_CnnEouHostResultMacAddr_Object = MibTableColumn
cnnEouHostResultMacAddr = _CnnEouHostResultMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 5),
    _CnnEouHostResultMacAddr_Type()
)
cnnEouHostResultMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultMacAddr.setDescription("Indicates The MAC address of the detected host.")
_CnnEouHostResultAuthType_Type = CnnEouAuthType
_CnnEouHostResultAuthType_Object = MibTableColumn
cnnEouHostResultAuthType = _CnnEouHostResultAuthType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 6),
    _CnnEouHostResultAuthType_Type()
)
cnnEouHostResultAuthType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultAuthType.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultAuthType.setDescription("This object indicates the authentication type used in the posture validation process for this detected host.")
_CnnEouHostResultPostureToken_Type = CnnEouPostureToken
_CnnEouHostResultPostureToken_Object = MibTableColumn
cnnEouHostResultPostureToken = _CnnEouHostResultPostureToken_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 7),
    _CnnEouHostResultPostureToken_Type()
)
cnnEouHostResultPostureToken.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultPostureToken.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnnEouHostResultPostureToken.setDescription("Indicates the posture token of the detected host. During the posture validation process, the host will be placed into a particular category and have a token assigned to it. This assignment will depend on the state of the software that is resident on the host. The host will have specific right to access network based on the token assigned. This object is deprecated and replaced by cnnEouHostResultPostureTokenStr")
_CnnEouHostResultAge_Type = Unsigned32
_CnnEouHostResultAge_Object = MibTableColumn
cnnEouHostResultAge = _CnnEouHostResultAge_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 8),
    _CnnEouHostResultAge_Type()
)
cnnEouHostResultAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultAge.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultAge.setUnits("minutes")
if mibBuilder.loadTexts:
    cnnEouHostResultAge.setDescription("Indicates the length of time, in minutes, that host has been connected.")
_CnnEouHostResultUrlRedir_Type = CiscoURLString
_CnnEouHostResultUrlRedir_Object = MibTableColumn
cnnEouHostResultUrlRedir = _CnnEouHostResultUrlRedir_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 9),
    _CnnEouHostResultUrlRedir_Type()
)
cnnEouHostResultUrlRedir.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultUrlRedir.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultUrlRedir.setDescription("This object specifies the URL(Web page) where the latest Anti-Virus file can be downloaded or upgraded, if the detected host fails the credential validation then it may require remediation.")
_CnnEouHostResultAclName_Type = SnmpAdminString
_CnnEouHostResultAclName_Object = MibTableColumn
cnnEouHostResultAclName = _CnnEouHostResultAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 10),
    _CnnEouHostResultAclName_Type()
)
cnnEouHostResultAclName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultAclName.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultAclName.setDescription("The mapped ACL to this detected host. A character string for an ACL (Access Control List) name. Valid characters are a-z, A-Z, 0-9, ,'#', '-', '_' and '.'. Some devices may require that an ACL name contains at least one non-numeric character. ACL name is case sensitive.")
_CnnEouHostResultStatusQryPeriod_Type = Unsigned32
_CnnEouHostResultStatusQryPeriod_Object = MibTableColumn
cnnEouHostResultStatusQryPeriod = _CnnEouHostResultStatusQryPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 11),
    _CnnEouHostResultStatusQryPeriod_Type()
)
cnnEouHostResultStatusQryPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultStatusQryPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultStatusQryPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouHostResultStatusQryPeriod.setDescription("The timeout period, in seconds, for the status query after revalidation at this interface.")
_CnnEouHostResultRevalidatePeriod_Type = Unsigned32
_CnnEouHostResultRevalidatePeriod_Object = MibTableColumn
cnnEouHostResultRevalidatePeriod = _CnnEouHostResultRevalidatePeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 12),
    _CnnEouHostResultRevalidatePeriod_Type()
)
cnnEouHostResultRevalidatePeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultRevalidatePeriod.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultRevalidatePeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnEouHostResultRevalidatePeriod.setDescription("The timeout period, in second, for the revalidation at this interface.")
_CnnEouHostResultState_Type = CnnEouState
_CnnEouHostResultState_Object = MibTableColumn
cnnEouHostResultState = _CnnEouHostResultState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 13),
    _CnnEouHostResultState_Type()
)
cnnEouHostResultState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultState.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultState.setDescription("Indicates the current EOU state of this detected host.")
_CnnEouHostResultPostureTokenStr_Type = CnnEouPostureTokenString
_CnnEouHostResultPostureTokenStr_Object = MibTableColumn
cnnEouHostResultPostureTokenStr = _CnnEouHostResultPostureTokenStr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 14),
    _CnnEouHostResultPostureTokenStr_Type()
)
cnnEouHostResultPostureTokenStr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultPostureTokenStr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultPostureTokenStr.setDescription("Indicates the posture token string of the detected host. During the posture validation process, the host will be placed into a particular category and have a token assigned to it. This assignment will depend on the state of the software that is resident on the host. The host will have specific right to access network based on the token assigned.")
_CnnEouHostResultUrlRedirectAcl_Type = SnmpAdminString
_CnnEouHostResultUrlRedirectAcl_Object = MibTableColumn
cnnEouHostResultUrlRedirectAcl = _CnnEouHostResultUrlRedirectAcl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 15),
    _CnnEouHostResultUrlRedirectAcl_Type()
)
cnnEouHostResultUrlRedirectAcl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultUrlRedirectAcl.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultUrlRedirectAcl.setDescription("Indicates the name of the access control list(ACL) for URL redirection. Any ingress HTTP from the host that matches this ACL will be subjected to redirection to the URL (Web page) specified in cnnEouHostResultUrlRedir.")
_CnnEouHostResultTagName_Type = SnmpAdminString
_CnnEouHostResultTagName_Object = MibTableColumn
cnnEouHostResultTagName = _CnnEouHostResultTagName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 16),
    _CnnEouHostResultTagName_Type()
)
cnnEouHostResultTagName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultTagName.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultTagName.setDescription("Indicates the tag which is received as a policy response from the ACS server for the detected host.")
_CnnEouHostResultAuditSessionId_Type = SnmpAdminString
_CnnEouHostResultAuditSessionId_Object = MibTableColumn
cnnEouHostResultAuditSessionId = _CnnEouHostResultAuditSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 17),
    _CnnEouHostResultAuditSessionId_Type()
)
cnnEouHostResultAuditSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultAuditSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultAuditSessionId.setDescription("This object uniquely identifies a host session. Session ID is included in access requests to AAA server and in Web requests to Audit server.")
_CnnEouHostResultAaaFailPolicy_Type = SnmpAdminString
_CnnEouHostResultAaaFailPolicy_Object = MibTableColumn
cnnEouHostResultAaaFailPolicy = _CnnEouHostResultAaaFailPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 8, 1, 18),
    _CnnEouHostResultAaaFailPolicy_Type()
)
cnnEouHostResultAaaFailPolicy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnnEouHostResultAaaFailPolicy.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostResultAaaFailPolicy.setDescription("This object indicates the name of policy template to be applied when EouHostResultState is 'aaaFail'.")
_CnnEouHostValidatePostureTokenStr_Type = CnnEouPostureTokenString
_CnnEouHostValidatePostureTokenStr_Object = MibScalar
cnnEouHostValidatePostureTokenStr = _CnnEouHostValidatePostureTokenStr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 4, 9),
    _CnnEouHostValidatePostureTokenStr_Type()
)
cnnEouHostValidatePostureTokenStr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouHostValidatePostureTokenStr.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouHostValidatePostureTokenStr.setDescription("Posture token string for a detected host.")
_CnnIpDeviceTrackingObjects_ObjectIdentity = ObjectIdentity
cnnIpDeviceTrackingObjects = _CnnIpDeviceTrackingObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 5)
)
_CnnIpDeviceTrackingEnabled_Type = TruthValue
_CnnIpDeviceTrackingEnabled_Object = MibScalar
cnnIpDeviceTrackingEnabled = _CnnIpDeviceTrackingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 5, 1),
    _CnnIpDeviceTrackingEnabled_Type()
)
cnnIpDeviceTrackingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnIpDeviceTrackingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cnnIpDeviceTrackingEnabled.setDescription("Specifies whether the IP device tracking feature is globally enabled or disabled on this device.")
_CnnIpDeviceTrackingProbeCount_Type = Unsigned32
_CnnIpDeviceTrackingProbeCount_Object = MibScalar
cnnIpDeviceTrackingProbeCount = _CnnIpDeviceTrackingProbeCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 5, 2),
    _CnnIpDeviceTrackingProbeCount_Type()
)
cnnIpDeviceTrackingProbeCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnIpDeviceTrackingProbeCount.setStatus("current")
if mibBuilder.loadTexts:
    cnnIpDeviceTrackingProbeCount.setDescription("Specifies the number of times that this device sends the ARP probe to an IP device before removing the IP device from the IP device tracking table.")
_CnnIpDeviceTrackingProbeInterval_Type = Unsigned32
_CnnIpDeviceTrackingProbeInterval_Object = MibScalar
cnnIpDeviceTrackingProbeInterval = _CnnIpDeviceTrackingProbeInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 5, 3),
    _CnnIpDeviceTrackingProbeInterval_Type()
)
cnnIpDeviceTrackingProbeInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnIpDeviceTrackingProbeInterval.setStatus("current")
if mibBuilder.loadTexts:
    cnnIpDeviceTrackingProbeInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cnnIpDeviceTrackingProbeInterval.setDescription("Specifies the number of the seconds that this device waits before resending the ARP probe.")
_CnnEouIfIpDevTrackConfigTable_Object = MibTable
cnnEouIfIpDevTrackConfigTable = _CnnEouIfIpDevTrackConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 5, 4)
)
if mibBuilder.loadTexts:
    cnnEouIfIpDevTrackConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfIpDevTrackConfigTable.setDescription("A table of IP Device Tracking configuration for EOU interfaces in the system.")
_CnnEouIfIpDevTrackConfigEntry_Object = MibTableRow
cnnEouIfIpDevTrackConfigEntry = _CnnEouIfIpDevTrackConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 5, 4, 1)
)
cnnEouIfIpDevTrackConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cnnEouIfIpDevTrackConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfIpDevTrackConfigEntry.setDescription("A set of EOU IP Device Tracking configuration information on an EOU interface.")
_CnnEouIfIpDevTrackEnabled_Type = TruthValue
_CnnEouIfIpDevTrackEnabled_Object = MibTableColumn
cnnEouIfIpDevTrackEnabled = _CnnEouIfIpDevTrackEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 1, 5, 4, 1, 1),
    _CnnEouIfIpDevTrackEnabled_Type()
)
cnnEouIfIpDevTrackEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnnEouIfIpDevTrackEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfIpDevTrackEnabled.setDescription("Specifies if IP Device Tracking feature is enabled on this interface.")
_CiscoNacNadMIBConformance_ObjectIdentity = ObjectIdentity
ciscoNacNadMIBConformance = _CiscoNacNadMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2)
)
_CiscoNacNadMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoNacNadMIBCompliances = _CiscoNacNadMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 1)
)
_CiscoNacNadMIBGroups_ObjectIdentity = ObjectIdentity
ciscoNacNadMIBGroups = _CiscoNacNadMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2)
)

# Managed Objects groups

ciscoNacNadEouGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 1)
)
ciscoNacNadEouGlobalGroup.setObjects(
      *(("CISCO-NAC-NAD-MIB", "cnnEouVersion"),
        ("CISCO-NAC-NAD-MIB", "cnnEouEnabled"),
        ("CISCO-NAC-NAD-MIB", "cnnEouAllowClientless"),
        ("CISCO-NAC-NAD-MIB", "cnnEouAllowIpStationId"),
        ("CISCO-NAC-NAD-MIB", "cnnEouLoggingEnabled"),
        ("CISCO-NAC-NAD-MIB", "cnnEouMaxRetry"),
        ("CISCO-NAC-NAD-MIB", "cnnEouPort"),
        ("CISCO-NAC-NAD-MIB", "cnnEouTimeoutAAA"),
        ("CISCO-NAC-NAD-MIB", "cnnEouTimeoutHoldPeriod"),
        ("CISCO-NAC-NAD-MIB", "cnnEouTimeoutRetransmit"),
        ("CISCO-NAC-NAD-MIB", "cnnEouTimeoutRevalidation"),
        ("CISCO-NAC-NAD-MIB", "cnnEouTimeoutStatusQuery"))
)
if mibBuilder.loadTexts:
    ciscoNacNadEouGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouGlobalGroup.setDescription("A collection of objects providing the global configuration on the NAD.")

ciscoNacNadEouAuthIpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 2)
)
ciscoNacNadEouAuthIpGroup.setObjects(
      *(("CISCO-NAC-NAD-MIB", "cnnEouAuthIpAddrMask"),
        ("CISCO-NAC-NAD-MIB", "cnnEouAuthIpPolicy"),
        ("CISCO-NAC-NAD-MIB", "cnnEouAuthIpStorageType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouAuthIpRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoNacNadEouAuthIpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouAuthIpGroup.setDescription("A collection of objects providing the configuration for the static authorization IP device with policy associated.")

ciscoNacNadEouAuthMacGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 3)
)
ciscoNacNadEouAuthMacGroup.setObjects(
      *(("CISCO-NAC-NAD-MIB", "cnnEouAuthMacAddrMask"),
        ("CISCO-NAC-NAD-MIB", "cnnEouAuthMacPolicy"),
        ("CISCO-NAC-NAD-MIB", "cnnEouAuthMacStorageType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouAuthMacRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoNacNadEouAuthMacGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouAuthMacGroup.setDescription("A collection of objects providing the configuration for the static authorization MAC device with policy associated.")

ciscoNacNadEouAuthDeviceTypeGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 4)
)
ciscoNacNadEouAuthDeviceTypeGrp.setObjects(
      *(("CISCO-NAC-NAD-MIB", "cnnEouAuthDeviceTypeStorageType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouAuthDeviceTypeRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoNacNadEouAuthDeviceTypeGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouAuthDeviceTypeGrp.setDescription("A collection of objects providing the configuration for the static authorization device identified by device type.")

ciscoNacNadEouIfConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 5)
)
ciscoNacNadEouIfConfigGroup.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouIfValidateAction")
)
if mibBuilder.loadTexts:
    ciscoNacNadEouIfConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouIfConfigGroup.setDescription("A collection of objects providing the interface configuration on the NAD.")

ciscoNacNadEouHostGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 6)
)
ciscoNacNadEouHostGroup.setObjects(
      *(("CISCO-NAC-NAD-MIB", "cnnEouHostValidateAction"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostValidateIpAddrType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostValidateIpAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostValidateMacAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostValidatePostureToken"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostMaxQueries"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryMask"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryInterface"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryIpAddrType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryIpAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryMacAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryPostureToken"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQuerySkipNHosts"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryMaxResultRows"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryTotalHosts"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryRows"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryCreateTime"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryStatus"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultAssocIf"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultIpAddrType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultIpAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultMacAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultAuthType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultPostureToken"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultStatusQryPeriod"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultRevalidatePeriod"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultState"))
)
if mibBuilder.loadTexts:
    ciscoNacNadEouHostGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoNacNadEouHostGroup.setDescription("A collection of objects providing the host configuration on the NAD.")

ciscoNacNadEouIfTimeoutGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 7)
)
ciscoNacNadEouIfTimeoutGroup.setObjects(
      *(("CISCO-NAC-NAD-MIB", "cnnEouIfTimeoutGlobalConfig"),
        ("CISCO-NAC-NAD-MIB", "cnnEouIfTimeoutAAA"),
        ("CISCO-NAC-NAD-MIB", "cnnEouIfTimeoutHoldPeriod"),
        ("CISCO-NAC-NAD-MIB", "cnnEouIfTimeoutRetransmit"),
        ("CISCO-NAC-NAD-MIB", "cnnEouIfTimeoutRevalidation"),
        ("CISCO-NAC-NAD-MIB", "cnnEouIfTimeoutStatusQuery"))
)
if mibBuilder.loadTexts:
    ciscoNacNadEouIfTimeoutGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouIfTimeoutGroup.setDescription("A collection of objects providing the timeout configuration on the interface.")

ciscoNacNadEouIfMaxRetryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 8)
)
ciscoNacNadEouIfMaxRetryGroup.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouIfMaxRetry")
)
if mibBuilder.loadTexts:
    ciscoNacNadEouIfMaxRetryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouIfMaxRetryGroup.setDescription("A collection of objects providing the max-retry configuration on the interface.")

ciscoNacNadEouRateLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 9)
)
ciscoNacNadEouRateLimitGroup.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouRateLimit")
)
if mibBuilder.loadTexts:
    ciscoNacNadEouRateLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouRateLimitGroup.setDescription("A collection of objects providing the rate limit configuration.")

ciscoNacNadEouIfAdminGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 10)
)
ciscoNacNadEouIfAdminGroup.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouIfAdminStatus")
)
if mibBuilder.loadTexts:
    ciscoNacNadEouIfAdminGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouIfAdminGroup.setDescription("A collection of objects providing the administrative configuration on the interfaces.")

ciscoNacNadEouHostAgeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 11)
)
ciscoNacNadEouHostAgeGroup.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouHostResultAge")
)
if mibBuilder.loadTexts:
    ciscoNacNadEouHostAgeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouHostAgeGroup.setDescription("A collection of objects providing the age information on the interface.")

ciscoNacNadEouHostUrlRedir = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 12)
)
ciscoNacNadEouHostUrlRedir.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouHostResultUrlRedir")
)
if mibBuilder.loadTexts:
    ciscoNacNadEouHostUrlRedir.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouHostUrlRedir.setDescription("A collection of objects providing the redirect URL information on the interface.")

ciscoNacNadEouHostAclGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 13)
)
ciscoNacNadEouHostAclGroup.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouHostResultAclName")
)
if mibBuilder.loadTexts:
    ciscoNacNadEouHostAclGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouHostAclGroup.setDescription("A collection of objects providing the ACL(Access Control List) information on the interface.")

ciscoNacNadEouIfAaaFailPolicyGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 14)
)
ciscoNacNadEouIfAaaFailPolicyGrp.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouIfAaaFailPolicy")
)
if mibBuilder.loadTexts:
    ciscoNacNadEouIfAaaFailPolicyGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouIfAaaFailPolicyGrp.setDescription("A collection of objects providing the AAA failed policy for the interface.")

ciscoNacNadEouHostGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 15)
)
ciscoNacNadEouHostGrp.setObjects(
      *(("CISCO-NAC-NAD-MIB", "cnnEouHostValidateAction"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostValidateIpAddrType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostValidateIpAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostValidateMacAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostValidatePostureTokenStr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostMaxQueries"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryMask"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryInterface"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryIpAddrType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryIpAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryMacAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryPostureTokenStr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQuerySkipNHosts"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryMaxResultRows"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryTotalHosts"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryRows"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryCreateTime"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostQueryStatus"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultAssocIf"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultIpAddrType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultIpAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultMacAddr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultAuthType"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultPostureTokenStr"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultStatusQryPeriod"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultRevalidatePeriod"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultState"))
)
if mibBuilder.loadTexts:
    ciscoNacNadEouHostGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouHostGrp.setDescription("A collection of objects providing the host configuration on the NAD.")

cnnIpDeviceTrackingConfigGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 16)
)
cnnIpDeviceTrackingConfigGrp.setObjects(
      *(("CISCO-NAC-NAD-MIB", "cnnIpDeviceTrackingEnabled"),
        ("CISCO-NAC-NAD-MIB", "cnnIpDeviceTrackingProbeCount"),
        ("CISCO-NAC-NAD-MIB", "cnnIpDeviceTrackingProbeInterval"))
)
if mibBuilder.loadTexts:
    cnnIpDeviceTrackingConfigGrp.setStatus("current")
if mibBuilder.loadTexts:
    cnnIpDeviceTrackingConfigGrp.setDescription("A collection of objects providing IP device tracking for the device.")

cnnEouCriticalRecoveryDelayGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 17)
)
cnnEouCriticalRecoveryDelayGrp.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouCriticalRecoveryDelay")
)
if mibBuilder.loadTexts:
    cnnEouCriticalRecoveryDelayGrp.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouCriticalRecoveryDelayGrp.setDescription("A collection of objects providing critical recovery delay for the device.")

cnnEouIfIpDevTrackConfigGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 18)
)
cnnEouIfIpDevTrackConfigGrp.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouIfIpDevTrackEnabled")
)
if mibBuilder.loadTexts:
    cnnEouIfIpDevTrackConfigGrp.setStatus("current")
if mibBuilder.loadTexts:
    cnnEouIfIpDevTrackConfigGrp.setDescription("A collection of objects providing EOU IP device tracking per interface in the device.")

ciscoNacNadRevalidateConfigGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 19)
)
ciscoNacNadRevalidateConfigGrp.setObjects(
    ("CISCO-NAC-NAD-MIB", "cnnEouRevalidationEnabled")
)
if mibBuilder.loadTexts:
    ciscoNacNadRevalidateConfigGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadRevalidateConfigGrp.setDescription("A collection of objects providing the globally configuration for the system.")

ciscoNacNadEouHostGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 20)
)
ciscoNacNadEouHostGroup1.setObjects(
      *(("CISCO-NAC-NAD-MIB", "cnnEouHostResultUrlRedirectAcl"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultTagName"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultAuditSessionId"),
        ("CISCO-NAC-NAD-MIB", "cnnEouHostResultAaaFailPolicy"))
)
if mibBuilder.loadTexts:
    ciscoNacNadEouHostGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouHostGroup1.setDescription("A collection of objects providing the host extension configuration on the NAD.")

ciscoNacNadEouIfExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 2, 21)
)
ciscoNacNadEouIfExtGroup.setObjects(
      *(("CISCO-NAC-NAD-MIB", "cnnEouIfAllowClientless"),
        ("CISCO-NAC-NAD-MIB", "cnnEouIfAllowIpStationId"))
)
if mibBuilder.loadTexts:
    ciscoNacNadEouIfExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNacNadEouIfExtGroup.setDescription("A collection of objects providing the interface extension configuration on the NAD.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoNacNadMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 1, 1)
)
ciscoNacNadMIBCompliance.setObjects(
      *(("CISCO-NAC-NAD-MIB", "ciscoNacNadEouGlobalGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthIpGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfConfigGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfTimeoutGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfMaxRetryGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouRateLimitGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfAdminGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthMacGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthDeviceTypeGrp"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostAgeGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostUrlRedir"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostAclGroup"))
)
if mibBuilder.loadTexts:
    ciscoNacNadMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNacNadMIBCompliance.setDescription("The compliance statement for the CISCO-NAC-NAD-MIB. OBJECT cnnEouAuthIpAddrType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses.")

ciscoNacNadMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 1, 2)
)
ciscoNacNadMIBCompliance2.setObjects(
      *(("CISCO-NAC-NAD-MIB", "ciscoNacNadEouGlobalGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthIpGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfConfigGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostGrp"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfTimeoutGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfMaxRetryGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouRateLimitGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfAdminGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthMacGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthDeviceTypeGrp"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostAgeGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostUrlRedir"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostAclGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfAaaFailPolicyGrp"),
        ("CISCO-NAC-NAD-MIB", "cnnIpDeviceTrackingConfigGrp"),
        ("CISCO-NAC-NAD-MIB", "cnnEouCriticalRecoveryDelayGrp"))
)
if mibBuilder.loadTexts:
    ciscoNacNadMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNacNadMIBCompliance2.setDescription("The compliance statement for the CISCO-NAC-NAD-MIB. OBJECT cnnEouAuthIpAddrType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses.")

ciscoNacNadMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 1, 3)
)
ciscoNacNadMIBCompliance3.setObjects(
      *(("CISCO-NAC-NAD-MIB", "ciscoNacNadEouGlobalGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthIpGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfConfigGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostGrp"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfTimeoutGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfMaxRetryGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouRateLimitGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfAdminGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthMacGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthDeviceTypeGrp"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostAgeGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostUrlRedir"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostAclGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfAaaFailPolicyGrp"),
        ("CISCO-NAC-NAD-MIB", "cnnIpDeviceTrackingConfigGrp"),
        ("CISCO-NAC-NAD-MIB", "cnnEouCriticalRecoveryDelayGrp"),
        ("CISCO-NAC-NAD-MIB", "cnnEouIfIpDevTrackConfigGrp"))
)
if mibBuilder.loadTexts:
    ciscoNacNadMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNacNadMIBCompliance3.setDescription("The compliance statement for the CISCO-NAC-NAD-MIB. OBJECT cnnEouAuthIpAddrType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses.")

ciscoNacNadMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 484, 2, 1, 4)
)
ciscoNacNadMIBCompliance4.setObjects(
      *(("CISCO-NAC-NAD-MIB", "ciscoNacNadEouGlobalGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthIpGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfConfigGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostGrp"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfTimeoutGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfMaxRetryGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouRateLimitGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfAdminGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthMacGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouAuthDeviceTypeGrp"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostAgeGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostUrlRedir"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostAclGroup"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfAaaFailPolicyGrp"),
        ("CISCO-NAC-NAD-MIB", "cnnIpDeviceTrackingConfigGrp"),
        ("CISCO-NAC-NAD-MIB", "cnnEouCriticalRecoveryDelayGrp"),
        ("CISCO-NAC-NAD-MIB", "cnnEouIfIpDevTrackConfigGrp"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadRevalidateConfigGrp"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouHostGroup1"),
        ("CISCO-NAC-NAD-MIB", "ciscoNacNadEouIfExtGroup"))
)
if mibBuilder.loadTexts:
    ciscoNacNadMIBCompliance4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNacNadMIBCompliance4.setDescription("The compliance statement for the CISCO-NAC-NAD-MIB. OBJECT cnnEouAuthIpAddrType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NAC-NAD-MIB",
    **{"ciscoNacNadMIB": ciscoNacNadMIB,
       "ciscoNacNadMIBNotifs": ciscoNacNadMIBNotifs,
       "ciscoNacNadMIBObjects": ciscoNacNadMIBObjects,
       "cnnEouGlobalObjects": cnnEouGlobalObjects,
       "cnnEouVersion": cnnEouVersion,
       "cnnEouEnabled": cnnEouEnabled,
       "cnnEouAllowClientless": cnnEouAllowClientless,
       "cnnEouAllowIpStationId": cnnEouAllowIpStationId,
       "cnnEouLoggingEnabled": cnnEouLoggingEnabled,
       "cnnEouMaxRetry": cnnEouMaxRetry,
       "cnnEouPort": cnnEouPort,
       "cnnEouRateLimit": cnnEouRateLimit,
       "cnnEouTimeoutAAA": cnnEouTimeoutAAA,
       "cnnEouTimeoutHoldPeriod": cnnEouTimeoutHoldPeriod,
       "cnnEouTimeoutRetransmit": cnnEouTimeoutRetransmit,
       "cnnEouTimeoutRevalidation": cnnEouTimeoutRevalidation,
       "cnnEouTimeoutStatusQuery": cnnEouTimeoutStatusQuery,
       "cnnEouCriticalRecoveryDelay": cnnEouCriticalRecoveryDelay,
       "cnnEouRevalidationEnabled": cnnEouRevalidationEnabled,
       "cnnEouAuthorizeLists": cnnEouAuthorizeLists,
       "cnnEouAuthIpTable": cnnEouAuthIpTable,
       "cnnEouAuthIpEntry": cnnEouAuthIpEntry,
       "cnnEouAuthIpAddrType": cnnEouAuthIpAddrType,
       "cnnEouAuthIpAddr": cnnEouAuthIpAddr,
       "cnnEouAuthIpAddrMask": cnnEouAuthIpAddrMask,
       "cnnEouAuthIpPolicy": cnnEouAuthIpPolicy,
       "cnnEouAuthIpStorageType": cnnEouAuthIpStorageType,
       "cnnEouAuthIpRowStatus": cnnEouAuthIpRowStatus,
       "cnnEouAuthMacTable": cnnEouAuthMacTable,
       "cnnEouAuthMacEntry": cnnEouAuthMacEntry,
       "cnnEouAuthMacAddr": cnnEouAuthMacAddr,
       "cnnEouAuthMacAddrMask": cnnEouAuthMacAddrMask,
       "cnnEouAuthMacPolicy": cnnEouAuthMacPolicy,
       "cnnEouAuthMacStorageType": cnnEouAuthMacStorageType,
       "cnnEouAuthMacRowStatus": cnnEouAuthMacRowStatus,
       "cnnEouAuthDeviceTypeTable": cnnEouAuthDeviceTypeTable,
       "cnnEouAuthDeviceTypeEntry": cnnEouAuthDeviceTypeEntry,
       "cnnEouAuthDeviceType": cnnEouAuthDeviceType,
       "cnnEouAuthDeviceTypeStorageType": cnnEouAuthDeviceTypeStorageType,
       "cnnEouAuthDeviceTypeRowStatus": cnnEouAuthDeviceTypeRowStatus,
       "cnnEouIfMIBObjects": cnnEouIfMIBObjects,
       "cnnEouIfConfigTable": cnnEouIfConfigTable,
       "cnnEouIfConfigEntry": cnnEouIfConfigEntry,
       "cnnEouIfAdminStatus": cnnEouIfAdminStatus,
       "cnnEouIfMaxRetry": cnnEouIfMaxRetry,
       "cnnEouIfValidateAction": cnnEouIfValidateAction,
       "cnnEouIfTimeoutGlobalConfig": cnnEouIfTimeoutGlobalConfig,
       "cnnEouIfTimeoutAAA": cnnEouIfTimeoutAAA,
       "cnnEouIfTimeoutHoldPeriod": cnnEouIfTimeoutHoldPeriod,
       "cnnEouIfTimeoutRetransmit": cnnEouIfTimeoutRetransmit,
       "cnnEouIfTimeoutRevalidation": cnnEouIfTimeoutRevalidation,
       "cnnEouIfTimeoutStatusQuery": cnnEouIfTimeoutStatusQuery,
       "cnnEouIfAaaFailPolicy": cnnEouIfAaaFailPolicy,
       "cnnEouIfAllowClientless": cnnEouIfAllowClientless,
       "cnnEouIfAllowIpStationId": cnnEouIfAllowIpStationId,
       "cnnEouHostMIBObjects": cnnEouHostMIBObjects,
       "cnnEouHostValidateAction": cnnEouHostValidateAction,
       "cnnEouHostValidateIpAddrType": cnnEouHostValidateIpAddrType,
       "cnnEouHostValidateIpAddr": cnnEouHostValidateIpAddr,
       "cnnEouHostValidateMacAddr": cnnEouHostValidateMacAddr,
       "cnnEouHostValidatePostureToken": cnnEouHostValidatePostureToken,
       "cnnEouHostMaxQueries": cnnEouHostMaxQueries,
       "cnnEouHostQueryTable": cnnEouHostQueryTable,
       "cnnEouHostQueryEntry": cnnEouHostQueryEntry,
       "cnnEouHostQueryIndex": cnnEouHostQueryIndex,
       "cnnEouHostQueryMask": cnnEouHostQueryMask,
       "cnnEouHostQueryInterface": cnnEouHostQueryInterface,
       "cnnEouHostQueryIpAddrType": cnnEouHostQueryIpAddrType,
       "cnnEouHostQueryIpAddr": cnnEouHostQueryIpAddr,
       "cnnEouHostQueryMacAddr": cnnEouHostQueryMacAddr,
       "cnnEouHostQueryPostureToken": cnnEouHostQueryPostureToken,
       "cnnEouHostQuerySkipNHosts": cnnEouHostQuerySkipNHosts,
       "cnnEouHostQueryMaxResultRows": cnnEouHostQueryMaxResultRows,
       "cnnEouHostQueryTotalHosts": cnnEouHostQueryTotalHosts,
       "cnnEouHostQueryRows": cnnEouHostQueryRows,
       "cnnEouHostQueryCreateTime": cnnEouHostQueryCreateTime,
       "cnnEouHostQueryStatus": cnnEouHostQueryStatus,
       "cnnEouHostQueryPostureTokenStr": cnnEouHostQueryPostureTokenStr,
       "cnnEouHostResultTable": cnnEouHostResultTable,
       "cnnEouHostResultEntry": cnnEouHostResultEntry,
       "cnnEouHostResultIndex": cnnEouHostResultIndex,
       "cnnEouHostResultAssocIf": cnnEouHostResultAssocIf,
       "cnnEouHostResultIpAddrType": cnnEouHostResultIpAddrType,
       "cnnEouHostResultIpAddr": cnnEouHostResultIpAddr,
       "cnnEouHostResultMacAddr": cnnEouHostResultMacAddr,
       "cnnEouHostResultAuthType": cnnEouHostResultAuthType,
       "cnnEouHostResultPostureToken": cnnEouHostResultPostureToken,
       "cnnEouHostResultAge": cnnEouHostResultAge,
       "cnnEouHostResultUrlRedir": cnnEouHostResultUrlRedir,
       "cnnEouHostResultAclName": cnnEouHostResultAclName,
       "cnnEouHostResultStatusQryPeriod": cnnEouHostResultStatusQryPeriod,
       "cnnEouHostResultRevalidatePeriod": cnnEouHostResultRevalidatePeriod,
       "cnnEouHostResultState": cnnEouHostResultState,
       "cnnEouHostResultPostureTokenStr": cnnEouHostResultPostureTokenStr,
       "cnnEouHostResultUrlRedirectAcl": cnnEouHostResultUrlRedirectAcl,
       "cnnEouHostResultTagName": cnnEouHostResultTagName,
       "cnnEouHostResultAuditSessionId": cnnEouHostResultAuditSessionId,
       "cnnEouHostResultAaaFailPolicy": cnnEouHostResultAaaFailPolicy,
       "cnnEouHostValidatePostureTokenStr": cnnEouHostValidatePostureTokenStr,
       "cnnIpDeviceTrackingObjects": cnnIpDeviceTrackingObjects,
       "cnnIpDeviceTrackingEnabled": cnnIpDeviceTrackingEnabled,
       "cnnIpDeviceTrackingProbeCount": cnnIpDeviceTrackingProbeCount,
       "cnnIpDeviceTrackingProbeInterval": cnnIpDeviceTrackingProbeInterval,
       "cnnEouIfIpDevTrackConfigTable": cnnEouIfIpDevTrackConfigTable,
       "cnnEouIfIpDevTrackConfigEntry": cnnEouIfIpDevTrackConfigEntry,
       "cnnEouIfIpDevTrackEnabled": cnnEouIfIpDevTrackEnabled,
       "ciscoNacNadMIBConformance": ciscoNacNadMIBConformance,
       "ciscoNacNadMIBCompliances": ciscoNacNadMIBCompliances,
       "ciscoNacNadMIBCompliance": ciscoNacNadMIBCompliance,
       "ciscoNacNadMIBCompliance2": ciscoNacNadMIBCompliance2,
       "ciscoNacNadMIBCompliance3": ciscoNacNadMIBCompliance3,
       "ciscoNacNadMIBCompliance4": ciscoNacNadMIBCompliance4,
       "ciscoNacNadMIBGroups": ciscoNacNadMIBGroups,
       "ciscoNacNadEouGlobalGroup": ciscoNacNadEouGlobalGroup,
       "ciscoNacNadEouAuthIpGroup": ciscoNacNadEouAuthIpGroup,
       "ciscoNacNadEouAuthMacGroup": ciscoNacNadEouAuthMacGroup,
       "ciscoNacNadEouAuthDeviceTypeGrp": ciscoNacNadEouAuthDeviceTypeGrp,
       "ciscoNacNadEouIfConfigGroup": ciscoNacNadEouIfConfigGroup,
       "ciscoNacNadEouHostGroup": ciscoNacNadEouHostGroup,
       "ciscoNacNadEouIfTimeoutGroup": ciscoNacNadEouIfTimeoutGroup,
       "ciscoNacNadEouIfMaxRetryGroup": ciscoNacNadEouIfMaxRetryGroup,
       "ciscoNacNadEouRateLimitGroup": ciscoNacNadEouRateLimitGroup,
       "ciscoNacNadEouIfAdminGroup": ciscoNacNadEouIfAdminGroup,
       "ciscoNacNadEouHostAgeGroup": ciscoNacNadEouHostAgeGroup,
       "ciscoNacNadEouHostUrlRedir": ciscoNacNadEouHostUrlRedir,
       "ciscoNacNadEouHostAclGroup": ciscoNacNadEouHostAclGroup,
       "ciscoNacNadEouIfAaaFailPolicyGrp": ciscoNacNadEouIfAaaFailPolicyGrp,
       "ciscoNacNadEouHostGrp": ciscoNacNadEouHostGrp,
       "cnnIpDeviceTrackingConfigGrp": cnnIpDeviceTrackingConfigGrp,
       "cnnEouCriticalRecoveryDelayGrp": cnnEouCriticalRecoveryDelayGrp,
       "cnnEouIfIpDevTrackConfigGrp": cnnEouIfIpDevTrackConfigGrp,
       "ciscoNacNadRevalidateConfigGrp": ciscoNacNadRevalidateConfigGrp,
       "ciscoNacNadEouHostGroup1": ciscoNacNadEouHostGroup1,
       "ciscoNacNadEouIfExtGroup": ciscoNacNadEouIfExtGroup}
)
