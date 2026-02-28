# SNMP MIB module (CISCO-LWAPP-CLOUD-SERVICES-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-CLOUD-SERVICES-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:43:49 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoLwappCloudServicesMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838)
)
if mibBuilder.loadTexts:
    ciscoLwappCloudServicesMIB.setRevisions(
        ("2018-07-03 00:00",
         "2018-04-24 00:00",
         "2017-12-21 00:00",
         "2017-02-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappCloudServicesMIB.setLastUpdated("201807030000Z")
if mibBuilder.loadTexts:
    ciscoLwappCloudServicesMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappCloudServicesMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappCloudServicesMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central controllers, that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. This MIB provides configuration of Network Assurance (NA) ,Connected Mobility Experience (CMX) and Data Externalization(dx) which comes under Cloud services. Network Assurance (NA) Its a cloud based Assurance which provided by Cisco to monitor the health of the network by collecting data from controllers and Sensors. Connected Mobility Experience (CMX) The MIB is used for programming Cloud based CMX services. The Network Mobility Service Protocol(NMSP) data is exported to CMX Cloud Server through https connection. The NMSP encoding will remain as it is for the TCP/TLS connection. Use the MIB for configuring URL and Token ID and to enable this serrvice. The Controller will act as https client and will establish https connection with CMX URL. Controller will verify the CMX cloud server while the cloud server will authenticate the Controller using the configured id-token. Data Externalization(dx) dx is a feature in wlc which allows it to collect the data which may get published to the NA server for analaytics. The relationship between CC, NA server and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ + + + + + + + CC + + CC +.....+ NA + + + + + + + +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +..........+ + + + + + + + + + AP + + AP + + AP +......+ SENSOR + + + + + + + + AP + +......+ +......+ +......+ +..........+ . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ + + + + + + + + + MN + + MN + + MN + + MN + + + + + + + + + +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends them to the controller to which it is logically connected. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the Central Controller. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Mobile Node and client are used interchangeably. Sensors These are wireless clients which periodically connect to a wireless network, run some tests and report back the test status to Cisco Network Assurance Server. The sensors are controlled and instructed by the Network Assurance server. APs can be tentatively put in Sensor mode to do the Sensor Job. There can be dedicated sensors as well. Filtered Channels ( FC ) These are user-defined channels which use the filters configured by the user to choose and carry the required data.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_ClCSMIBNotifs_ObjectIdentity = ObjectIdentity
clCSMIBNotifs = _ClCSMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 0)
)
_ClCSNANotifs_ObjectIdentity = ObjectIdentity
clCSNANotifs = _ClCSNANotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 0, 0)
)
_ClCSSecTunNotifs_ObjectIdentity = ObjectIdentity
clCSSecTunNotifs = _ClCSSecTunNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 0, 1)
)
_ClCSMIBObjects_ObjectIdentity = ObjectIdentity
clCSMIBObjects = _ClCSMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1)
)
_ClCSNAObjects_ObjectIdentity = ObjectIdentity
clCSNAObjects = _ClCSNAObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1)
)
_ClCSNAServerConfig_ObjectIdentity = ObjectIdentity
clCSNAServerConfig = _ClCSNAServerConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 1)
)


class _ClCSNAServerUrl_Type(SnmpAdminString):
    """Custom type clCSNAServerUrl based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSNAServerUrl_Type.__name__ = "SnmpAdminString"
_ClCSNAServerUrl_Object = MibScalar
clCSNAServerUrl = _ClCSNAServerUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 1, 1),
    _ClCSNAServerUrl_Type()
)
clCSNAServerUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNAServerUrl.setStatus("current")
if mibBuilder.loadTexts:
    clCSNAServerUrl.setDescription("This object specifies the URL for network assurance server.")


class _ClCSNAServerIdToken_Type(SnmpAdminString):
    """Custom type clCSNAServerIdToken based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSNAServerIdToken_Type.__name__ = "SnmpAdminString"
_ClCSNAServerIdToken_Object = MibScalar
clCSNAServerIdToken = _ClCSNAServerIdToken_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 1, 2),
    _ClCSNAServerIdToken_Type()
)
clCSNAServerIdToken.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNAServerIdToken.setStatus("current")
if mibBuilder.loadTexts:
    clCSNAServerIdToken.setDescription("This object specifies the token id for network assurance server.")


class _ClCSNAServerOnchangeEnable_Type(TruthValue):
    """Custom type clCSNAServerOnchangeEnable based on TruthValue"""
    defaultValue = 2


_ClCSNAServerOnchangeEnable_Type.__name__ = "TruthValue"
_ClCSNAServerOnchangeEnable_Object = MibScalar
clCSNAServerOnchangeEnable = _ClCSNAServerOnchangeEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 1, 3),
    _ClCSNAServerOnchangeEnable_Type()
)
clCSNAServerOnchangeEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNAServerOnchangeEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSNAServerOnchangeEnable.setDescription("This object specifies the type of telemetry data that will be externalized from the controller. The type can be bulk or onChange. With onChange enabled, NA server will receive only the change in data. With onChange disabled, NA server will receive the entire dataset(bulk) A value of 'true' indicates that onchange is enabled. A value of 'false' indicates that onChange is disabled. clCSNAServerOnchangeEnable object is superseded by clCSNAServerChannelOnChangeMode.")


class _ClCSNAServerSyncInterval_Type(Integer32):
    """Custom type clCSNAServerSyncInterval based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("fixed", 1),
          ("adaptive", 2))
    )


_ClCSNAServerSyncInterval_Type.__name__ = "Integer32"
_ClCSNAServerSyncInterval_Object = MibScalar
clCSNAServerSyncInterval = _ClCSNAServerSyncInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 1, 4),
    _ClCSNAServerSyncInterval_Type()
)
clCSNAServerSyncInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNAServerSyncInterval.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSNAServerSyncInterval.setDescription("This object specifies the frequency at which the telemetry data would be received at the NA server. fixed - The controller will provide the telemetry data once in every 5 minutes adaptive - The controller will provide the telemetry data once in every 30 seconds clCSNAServerSyncInterval object is superseded by clCSNAServerChannelSyncInterval.")


class _ClCSNAServerSubscriptionAction_Type(Integer32):
    """Custom type clCSNAServerSubscriptionAction based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("add", 1),
          ("remove", 2))
    )


_ClCSNAServerSubscriptionAction_Type.__name__ = "Integer32"
_ClCSNAServerSubscriptionAction_Object = MibScalar
clCSNAServerSubscriptionAction = _ClCSNAServerSubscriptionAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 1, 5),
    _ClCSNAServerSubscriptionAction_Type()
)
clCSNAServerSubscriptionAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNAServerSubscriptionAction.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSNAServerSubscriptionAction.setDescription("This object specifies the possible modifications to the data content in the telemetry stream sent to the NA server. add - will add the specified channel to the telemetry data stream remove - will remove the specified channel from the telemetry data stream clCSNAServerSubscriptionAction object is superseded by clCSNAServerChannelRowStatus.")


class _ClCSNAServerSubscriptionTopic_Type(Bits):
    """Custom type clCSNAServerSubscriptionTopic based on Bits"""
    namedValues = NamedValues(
        *(("system", 0),
          ("network", 1),
          ("client", 2),
          ("ap", 3),
          ("rogue", 4),
          ("interferer", 5),
          ("apEvent", 6),
          ("clientEvent", 7),
          ("scanReport", 8),
          ("clientDnsReport", 9),
          ("fra", 10),
          ("mapserver", 11))
    )

_ClCSNAServerSubscriptionTopic_Type.__name__ = "Bits"
_ClCSNAServerSubscriptionTopic_Object = MibScalar
clCSNAServerSubscriptionTopic = _ClCSNAServerSubscriptionTopic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 1, 6),
    _ClCSNAServerSubscriptionTopic_Type()
)
clCSNAServerSubscriptionTopic.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNAServerSubscriptionTopic.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSNAServerSubscriptionTopic.setDescription("This object specifies the channels that can be modified in the telemetry data stream that is sent to the NA server. The user can configure a channel from the given enums system(0) - Configures the system channel network(1) - Configures the network channel client(2) - Configures the client channel ap(3) - Configures the AP channel rogue(4) - Configures the rogue channel interferer(5) - Configures the interferer channel apEvent(6) - Configures the ap-event channel clientEvent(7) - Configures the client-event channel scanReport(8) - Configures the scan-report channel clientDnsReport(9) - Configures the client-dns-report channel fra(10) - Configures the fra channel mapserver(11) - Configures the mapserver channel clCSNAServerSubscriptionTopic object is superseded by clCSNAServerChannelName .")


class _CLCSNAServerResetSubscriptions_Type(TruthValue):
    """Custom type cLCSNAServerResetSubscriptions based on TruthValue"""
    defaultValue = 2


_CLCSNAServerResetSubscriptions_Type.__name__ = "TruthValue"
_CLCSNAServerResetSubscriptions_Object = MibScalar
cLCSNAServerResetSubscriptions = _CLCSNAServerResetSubscriptions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 1, 7),
    _CLCSNAServerResetSubscriptions_Type()
)
cLCSNAServerResetSubscriptions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLCSNAServerResetSubscriptions.setStatus("current")
if mibBuilder.loadTexts:
    cLCSNAServerResetSubscriptions.setDescription("This object specfies the option to reset NA server channel subscriptions to defaults. A value of 'true' indicates that subscriptions are reset. A value of 'false' indicates that subscriptions are not reset. User can only set the value 'true'. Read on this object always returns the value 'false'.")
_ClCSNAGlobalConfig_ObjectIdentity = ObjectIdentity
clCSNAGlobalConfig = _ClCSNAGlobalConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2)
)


class _ClCSNAEnable_Type(TruthValue):
    """Custom type clCSNAEnable based on TruthValue"""
    defaultValue = 1


_ClCSNAEnable_Type.__name__ = "TruthValue"
_ClCSNAEnable_Object = MibScalar
clCSNAEnable = _ClCSNAEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2, 1),
    _ClCSNAEnable_Type()
)
clCSNAEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNAEnable.setStatus("current")
if mibBuilder.loadTexts:
    clCSNAEnable.setDescription("This object specifies whether network assurance is enabled or disabled. A value of 'true' indicates that enables network assurance. A value of 'false' indicates that disables network assurance.")


class _ClCSNASensorBackhaulSSID_Type(SnmpAdminString):
    """Custom type clCSNASensorBackhaulSSID based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSNASensorBackhaulSSID_Type.__name__ = "SnmpAdminString"
_ClCSNASensorBackhaulSSID_Object = MibScalar
clCSNASensorBackhaulSSID = _ClCSNASensorBackhaulSSID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2, 2),
    _ClCSNASensorBackhaulSSID_Type()
)
clCSNASensorBackhaulSSID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulSSID.setStatus("current")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulSSID.setDescription("This object specifies the SSID for network assurance sensor backhaul.")


class _ClCSNASensorBackhaulAuthType_Type(Integer32):
    """Custom type clCSNASensorBackhaulAuthType based on Integer32"""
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
        *(("dot1x", 1),
          ("psk", 2),
          ("open", 3))
    )


_ClCSNASensorBackhaulAuthType_Type.__name__ = "Integer32"
_ClCSNASensorBackhaulAuthType_Object = MibScalar
clCSNASensorBackhaulAuthType = _ClCSNASensorBackhaulAuthType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2, 3),
    _ClCSNASensorBackhaulAuthType_Type()
)
clCSNASensorBackhaulAuthType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulAuthType.setStatus("current")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulAuthType.setDescription("This object specifies about authentication type of network assurance sensor backhaul. dot1x(1): This value represents the authentication type as dot1x. psk(2): This value represents the authentication type as psk. open(3): This value represents the authentication type as open.")


class _ClCSNASensorBackhaulEapType_Type(Integer32):
    """Custom type clCSNASensorBackhaulEapType based on Integer32"""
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
        *(("eapfast", 1),
          ("peap", 2),
          ("none", 3))
    )


_ClCSNASensorBackhaulEapType_Type.__name__ = "Integer32"
_ClCSNASensorBackhaulEapType_Object = MibScalar
clCSNASensorBackhaulEapType = _ClCSNASensorBackhaulEapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2, 4),
    _ClCSNASensorBackhaulEapType_Type()
)
clCSNASensorBackhaulEapType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulEapType.setStatus("current")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulEapType.setDescription("This object specifies about Extensible Authentication Protocol (EAP) type of network assurance sensor backhaul. eapfast(1): This value represents the EAP type as eapfast. peap(2): This value represents the EAP type as peap. none(3): This value represents the EAP type as none.")


class _ClCSNASensorBackhaulUsername_Type(SnmpAdminString):
    """Custom type clCSNASensorBackhaulUsername based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSNASensorBackhaulUsername_Type.__name__ = "SnmpAdminString"
_ClCSNASensorBackhaulUsername_Object = MibScalar
clCSNASensorBackhaulUsername = _ClCSNASensorBackhaulUsername_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2, 5),
    _ClCSNASensorBackhaulUsername_Type()
)
clCSNASensorBackhaulUsername.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulUsername.setStatus("current")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulUsername.setDescription("This object specifies about the username for dot1x type authentication type of cloud services sensor backhaul.")


class _ClCSNASensorBackhaulPassword_Type(SnmpAdminString):
    """Custom type clCSNASensorBackhaulPassword based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSNASensorBackhaulPassword_Type.__name__ = "SnmpAdminString"
_ClCSNASensorBackhaulPassword_Object = MibScalar
clCSNASensorBackhaulPassword = _ClCSNASensorBackhaulPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2, 6),
    _ClCSNASensorBackhaulPassword_Type()
)
clCSNASensorBackhaulPassword.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulPassword.setStatus("current")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulPassword.setDescription("This object specifies about the password for dot1x authentication type of network assurance sensor backhaul.")


class _ClCSNASensorBackhaulPskMode_Type(Integer32):
    """Custom type clCSNASensorBackhaulPskMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ascii", 1),
          ("hex", 2))
    )


_ClCSNASensorBackhaulPskMode_Type.__name__ = "Integer32"
_ClCSNASensorBackhaulPskMode_Object = MibScalar
clCSNASensorBackhaulPskMode = _ClCSNASensorBackhaulPskMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2, 7),
    _ClCSNASensorBackhaulPskMode_Type()
)
clCSNASensorBackhaulPskMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulPskMode.setStatus("current")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulPskMode.setDescription("This object specifies about the psk mode for psk authentication type of network assurance for sensor backhaul. ascii(1): This value represents psk mode as ascii. hex(2):This value represents psk mode as hex.")


class _ClCSNASensorBackhaulPsk_Type(SnmpAdminString):
    """Custom type clCSNASensorBackhaulPsk based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSNASensorBackhaulPsk_Type.__name__ = "SnmpAdminString"
_ClCSNASensorBackhaulPsk_Object = MibScalar
clCSNASensorBackhaulPsk = _ClCSNASensorBackhaulPsk_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2, 8),
    _ClCSNASensorBackhaulPsk_Type()
)
clCSNASensorBackhaulPsk.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulPsk.setStatus("current")
if mibBuilder.loadTexts:
    clCSNASensorBackhaulPsk.setDescription("This object specifies about the psk value for psk authentication type of network assurance for sensor backhaul.")


class _ClCSNAASIEnable_Type(TruthValue):
    """Custom type clCSNAASIEnable based on TruthValue"""
    defaultValue = 2


_ClCSNAASIEnable_Type.__name__ = "TruthValue"
_ClCSNAASIEnable_Object = MibScalar
clCSNAASIEnable = _ClCSNAASIEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2, 9),
    _ClCSNAASIEnable_Type()
)
clCSNAASIEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNAASIEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSNAASIEnable.setDescription("This object specifies whether Network Assurance Adaptive Sync Interval (ASI) mode is enabled or disabled. A value of 'true' indicates that Network Assurance ASI mode is enabled. A value of 'false' indicates that network assurance ASI mode is disabled.")


class _ClCSNADiffSyncEnable_Type(TruthValue):
    """Custom type clCSNADiffSyncEnable based on TruthValue"""
    defaultValue = 2


_ClCSNADiffSyncEnable_Type.__name__ = "TruthValue"
_ClCSNADiffSyncEnable_Object = MibScalar
clCSNADiffSyncEnable = _ClCSNADiffSyncEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 2, 10),
    _ClCSNADiffSyncEnable_Type()
)
clCSNADiffSyncEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSNADiffSyncEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSNADiffSyncEnable.setDescription("This object specifies whether Network Assurance diff sync is enabled or disabled. In diff sync mode only modified parameters are externalized from the controller. A value of 'true' indicates that network assurance diff sync mode is enabled. A value of 'false' indicates that network assurance diff sync mode is disabled.")
_ClCSNATrapMgmtObjects_ObjectIdentity = ObjectIdentity
clCSNATrapMgmtObjects = _ClCSNATrapMgmtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 3)
)
_ClCSNASensorLradMacAddr_Type = MacAddress
_ClCSNASensorLradMacAddr_Object = MibScalar
clCSNASensorLradMacAddr = _ClCSNASensorLradMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 3, 1),
    _ClCSNASensorLradMacAddr_Type()
)
clCSNASensorLradMacAddr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    clCSNASensorLradMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    clCSNASensorLradMacAddr.setDescription("This object represents the AP mac adress of the sensor.")


class _ClCSNASensorStatus_Type(Integer32):
    """Custom type clCSNASensorStatus based on Integer32"""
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
              15)
        )
    )
    namedValues = NamedValues(
        *(("wsaNoUpdate", 1),
          ("wsaStatusOk", 2),
          ("wsaServerUrlNotReachable", 3),
          ("wsaServerwrongIdToken", 4),
          ("wsaServerProxyNotReachable", 5),
          ("wsaSensorIntf24Error", 6),
          ("wsaSensorIntf24ProxyError", 7),
          ("wsaSensorIntf50Error", 8),
          ("wsaSensorIntf50ProxyError", 9),
          ("wsaApLicenseDenied", 10),
          ("wsaNAServerUnreachable", 11),
          ("wsaAttemptAssocToRoot", 12),
          ("wsaAssocToRoot", 13),
          ("wsaTestCfgRcvd", 14),
          ("wsaStatusmax", 15))
    )


_ClCSNASensorStatus_Type.__name__ = "Integer32"
_ClCSNASensorStatus_Object = MibScalar
clCSNASensorStatus = _ClCSNASensorStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 3, 2),
    _ClCSNASensorStatus_Type()
)
clCSNASensorStatus.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    clCSNASensorStatus.setStatus("current")
if mibBuilder.loadTexts:
    clCSNASensorStatus.setDescription("This object specifies Sensor reachablity to NA Server. wsaNoUpdate(1): This value indicated that NA server status as no update. wsaStatusOk(2): This value indicated that NA server status as Reachable. wsaServerUrlNotReachable(3): This value indicated that NA server status as Url not reachable. wsaServerwrongIdToken(4): This value indicated that NA server status as Wrong Id token configured. wsaServerProxyNotReachable(5): This value indicated that NA server status as Proxy server not reachable. wsaSensorIntf24Error(6): This value indicated that NA server status as Sensor backhaul error. wsaSensorIntf24ProxyError(7): This value indicated that NA server status as Sensor backhaul error. wsaSensorIntf50Error(8): This value indicated that NA server status as Sensor backhaul error. wsaSensorIntf50ProxyError(9): This value indicated that NA server status as Sensor backhaul error. wsaApLicenseDenied(10): This value indicated that NA server status as License denied. wsaNAServerUnreachable(11): This value indicated that NA server status as Cloud server not reachable. wsaAttemptAssocToRoot(12): This value indicated that NA server status as attempeting the assocation. wsaAssocToRoot(13): This value indicated that NA server status as Associated to Root. wsaTestCfgRcvd(14): This value indicated that NA server status as Test coverage Recieved. wsaStatusmax(15): This value indicated that NA server status as Status maximum.")


class _ClCSNASensorErrCode_Type(Integer32):
    """Custom type clCSNASensorErrCode based on Integer32"""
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
        *(("wsaSensorBackhaulWronSsid", 1),
          ("wsaSensorBackhaulInvalidCredential", 2),
          ("wsaSensorConnError", 3),
          ("wsaNAServerNotFound", 4),
          ("wsaNAServerInternalError", 5))
    )


_ClCSNASensorErrCode_Type.__name__ = "Integer32"
_ClCSNASensorErrCode_Object = MibScalar
clCSNASensorErrCode = _ClCSNASensorErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 3, 3),
    _ClCSNASensorErrCode_Type()
)
clCSNASensorErrCode.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    clCSNASensorErrCode.setStatus("current")
if mibBuilder.loadTexts:
    clCSNASensorErrCode.setDescription("This object represents Sensor conectivity status. wsaSensorBackhaulWronSsid(1): This value indicated that NA server status as Invalid ssid. wsaSensorBackhaulInvalidCredential(2): This value indicated that NA server status as Invalid credentials. wsaSensorConnError(3): This value indicated that NA server status as Sensor connection error. wsaNAServerNotFound(4): This value indicated that NA server status as Server not found-404 wsaNAServerInternalError(5):This value indicated that NA server status as Sensor connection error.")
_ClCSNAServerConfigTable_ObjectIdentity = ObjectIdentity
clCSNAServerConfigTable = _ClCSNAServerConfigTable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 4)
)
_CLCSNAServerChannelTable_Object = MibTable
cLCSNAServerChannelTable = _CLCSNAServerChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cLCSNAServerChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cLCSNAServerChannelTable.setDescription("This table represents NA server subscription channel related configurations.")
_CLCSNAServerChannelEntry_Object = MibTableRow
cLCSNAServerChannelEntry = _CLCSNAServerChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 4, 1, 1)
)
cLCSNAServerChannelEntry.setIndexNames(
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerChannelName"),
)
if mibBuilder.loadTexts:
    cLCSNAServerChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLCSNAServerChannelEntry.setDescription("Each entry in this table represents and includes the attributes needed for subscribing a NA server channel")
_ClCSNAServerChannelName_Type = SnmpAdminString
_ClCSNAServerChannelName_Object = MibTableColumn
clCSNAServerChannelName = _ClCSNAServerChannelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 4, 1, 1, 1),
    _ClCSNAServerChannelName_Type()
)
clCSNAServerChannelName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clCSNAServerChannelName.setStatus("current")
if mibBuilder.loadTexts:
    clCSNAServerChannelName.setDescription("This object specifies the NA server channel name to subscribe/unsubscribe/set sync interval/set on-change mode based on the value of respective objects. 'ap': This value indicates aps channel. 'ap-fra': This value indicates ap-fra channel. 'ap-capwap': This value indicates ap-capwap channel. 'ap-channel': This value indicates ap-channel channel. 'ap-fra-sensor': This value indicates ap-fra-sensor channel. 'ap-interface-stats': This value indicates ap-interface-stats channel. 'ap-inventory': This value indicates ap-inventory channel. 'ap-network-stats': This value indicates ap-network-stats channel. 'ap-reports': This value indicates ap-reports channel. 'ap-rf': This value indicates ap-rf channel. 'ap-rf-neighbors': This value indicates ap-rf-neighbors channel. 'ap-rf-stats': This value indicates ap-rf-stats channel. 'ap-events': This value indicates ap-events channel. 'ap-system': This value indicates ap-system channel. 'cdp': This value indicates cdp channel. 'client-app-stats': This value indicates client-app-stats channel. 'client-mobility-stats': This value indicates client-mobility-stats channel. 'client-network-stats': This value indicates client-network-stats channel. 'client-policies': This value indicates client-policies channel. 'client-reports': This value indicates client-reports channel. 'client-rf-measurements': This value indicates client-rf-measurements channel. 'client-traffic-measurements': This value indicates client-traffic-measurements channel. 'client-wireless-stats': This value indicates client-wireless-stats channel. 'client-dns-reports': This value indicates client-dns-reports channel. 'client-events': This value indicates client-events channel. 'client': This value indicates clients channel. 'dhcp': This value indicates dhcp channel. 'eogre': This value indicates eogre channel. 'fabric': This value indicates fabric channel. 'interferers': This value indicates interferers channel. 'licensing': This value indicates licensing channel. 'mobility': This value indicates mobility channel. 'ndp': This value indicates ndp channel. 'radius-events': This value indicates radius-events channel. 'radius': This value indicates radius channel. 'redundancy-events': This value indicates redundancy-events channel. 'redundancy': This value indicates redundancy channel. 'rogues': This value indicates rogues channel. 'scan-reports': This value indicates scan-reports channel. 'system-core-stats': This value indicates system-core-stats channel. 'system-dataplane-stats': This value indicates system-dataplane-stats channel. 'system-general-stats': This value indicates system-general-stats channel. 'system-port-stats': This value indicates system-port-stats channel. 'system-process-stats': This value indicates system-process-stats channel. 'tacacs': This value indicates tacacs channel. <filter channel name> : User can also specify filter channel name to subscribe")


class _ClCSNAServerChannelSyncInterval_Type(Integer32):
    """Custom type clCSNAServerChannelSyncInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(15,
              30,
              60,
              300)
        )
    )
    namedValues = NamedValues(
        *(("fifteen", 15),
          ("thirty", 30),
          ("sixty", 60),
          ("threehundred", 300))
    )


_ClCSNAServerChannelSyncInterval_Type.__name__ = "Integer32"
_ClCSNAServerChannelSyncInterval_Object = MibTableColumn
clCSNAServerChannelSyncInterval = _ClCSNAServerChannelSyncInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 4, 1, 1, 2),
    _ClCSNAServerChannelSyncInterval_Type()
)
clCSNAServerChannelSyncInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clCSNAServerChannelSyncInterval.setStatus("current")
if mibBuilder.loadTexts:
    clCSNAServerChannelSyncInterval.setUnits("Seconds")
if mibBuilder.loadTexts:
    clCSNAServerChannelSyncInterval.setDescription("This object specifies the NA server channel sync interval. fifteen(15): This value indicates 15 sec interval thirty(30): This value indicates 30 sec interval sixty(60): This value indicates 60 sec interval threehundred(300): This value indicates 300 sec interval. This object can't be used to set interval for filter-channels.")
_ClCSNAServerChannelOnChangeMode_Type = TruthValue
_ClCSNAServerChannelOnChangeMode_Object = MibTableColumn
clCSNAServerChannelOnChangeMode = _ClCSNAServerChannelOnChangeMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 4, 1, 1, 3),
    _ClCSNAServerChannelOnChangeMode_Type()
)
clCSNAServerChannelOnChangeMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clCSNAServerChannelOnChangeMode.setStatus("current")
if mibBuilder.loadTexts:
    clCSNAServerChannelOnChangeMode.setDescription("This object specifies the value of on-change mode of a NA server channel. Only the changed data is synced if it's enabled. A value of 'true' indicates that only changed data will be synced. A value of 'false' indicates that all the data present in DB will be synced. This object can't be used to set on-change mode for filter-channels.")


class _ClCSNAServerIsFilterChannel_Type(TruthValue):
    """Custom type clCSNAServerIsFilterChannel based on TruthValue"""
    defaultValue = 2


_ClCSNAServerIsFilterChannel_Type.__name__ = "TruthValue"
_ClCSNAServerIsFilterChannel_Object = MibTableColumn
clCSNAServerIsFilterChannel = _ClCSNAServerIsFilterChannel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 4, 1, 1, 4),
    _ClCSNAServerIsFilterChannel_Type()
)
clCSNAServerIsFilterChannel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clCSNAServerIsFilterChannel.setStatus("current")
if mibBuilder.loadTexts:
    clCSNAServerIsFilterChannel.setDescription("This object represents whether the given channel is filter channel or static channel. A value of 'true' indicates that the channel is filter channel A value of 'false' indicates that the channel is static channel")
_ClCSNAServerChannelRowStatus_Type = RowStatus
_ClCSNAServerChannelRowStatus_Object = MibTableColumn
clCSNAServerChannelRowStatus = _ClCSNAServerChannelRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 1, 4, 1, 1, 5),
    _ClCSNAServerChannelRowStatus_Type()
)
clCSNAServerChannelRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clCSNAServerChannelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clCSNAServerChannelRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_ClCSDXObjects_ObjectIdentity = ObjectIdentity
clCSDXObjects = _ClCSDXObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 2)
)
_ClCSDxConfig_ObjectIdentity = ObjectIdentity
clCSDxConfig = _ClCSDxConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 2, 1)
)


class _ClCSDxMode_Type(TruthValue):
    """Custom type clCSDxMode based on TruthValue"""
    defaultValue = 2


_ClCSDxMode_Type.__name__ = "TruthValue"
_ClCSDxMode_Object = MibScalar
clCSDxMode = _ClCSDxMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 2, 1, 1),
    _ClCSDxMode_Type()
)
clCSDxMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSDxMode.setStatus("current")
if mibBuilder.loadTexts:
    clCSDxMode.setDescription("This object specifies whether data externalization is enabled or disabled. A value of 'true' indicates that enables DX. A value of 'false' indicates that disables DX. It requires reboot after enable")
_ClCSCMXObjects_ObjectIdentity = ObjectIdentity
clCSCMXObjects = _ClCSCMXObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 3)
)
_ClCSCMXServerConfig_ObjectIdentity = ObjectIdentity
clCSCMXServerConfig = _ClCSCMXServerConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 3, 1)
)


class _ClCSCMXServerUrl_Type(SnmpAdminString):
    """Custom type clCSCMXServerUrl based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSCMXServerUrl_Type.__name__ = "SnmpAdminString"
_ClCSCMXServerUrl_Object = MibScalar
clCSCMXServerUrl = _ClCSCMXServerUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 3, 1, 1),
    _ClCSCMXServerUrl_Type()
)
clCSCMXServerUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSCMXServerUrl.setStatus("current")
if mibBuilder.loadTexts:
    clCSCMXServerUrl.setDescription("This object specifies the URL for cloud services server.")


class _ClCSCMXServerIdToken_Type(SnmpAdminString):
    """Custom type clCSCMXServerIdToken based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSCMXServerIdToken_Type.__name__ = "SnmpAdminString"
_ClCSCMXServerIdToken_Object = MibScalar
clCSCMXServerIdToken = _ClCSCMXServerIdToken_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 3, 1, 2),
    _ClCSCMXServerIdToken_Type()
)
clCSCMXServerIdToken.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSCMXServerIdToken.setStatus("current")
if mibBuilder.loadTexts:
    clCSCMXServerIdToken.setDescription("This object specifies the token id for cloud services server.")
_ClCSCMXConfig_ObjectIdentity = ObjectIdentity
clCSCMXConfig = _ClCSCMXConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 3, 2)
)


class _ClCSCMXEnable_Type(TruthValue):
    """Custom type clCSCMXEnable based on TruthValue"""
    defaultValue = 2


_ClCSCMXEnable_Type.__name__ = "TruthValue"
_ClCSCMXEnable_Object = MibScalar
clCSCMXEnable = _ClCSCMXEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 3, 2, 1),
    _ClCSCMXEnable_Type()
)
clCSCMXEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSCMXEnable.setStatus("current")
if mibBuilder.loadTexts:
    clCSCMXEnable.setDescription("This object specifies whether cloud services for CMX is enabled or disabled. A value of 'true' indicates that cloud services enables for CMX. A value of 'false' indicates that cloud services disables for CMX.")


class _ClCSCMXOnPremisesEnable_Type(TruthValue):
    """Custom type clCSCMXOnPremisesEnable based on TruthValue"""
    defaultValue = 1


_ClCSCMXOnPremisesEnable_Type.__name__ = "TruthValue"
_ClCSCMXOnPremisesEnable_Object = MibScalar
clCSCMXOnPremisesEnable = _ClCSCMXOnPremisesEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 3, 2, 2),
    _ClCSCMXOnPremisesEnable_Type()
)
clCSCMXOnPremisesEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSCMXOnPremisesEnable.setStatus("current")
if mibBuilder.loadTexts:
    clCSCMXOnPremisesEnable.setDescription("This object specifies whether NMSP service for on-premises CMX is enabled or disabled. A value of 'true' indicates that NMSP service is enabled for on-premises CMX. A value of 'false' indicates that NMSP service is disabled for on-premises CMX.")
_ClCSSecTunObjects_ObjectIdentity = ObjectIdentity
clCSSecTunObjects = _ClCSSecTunObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4)
)
_ClCSSecTunConfig_ObjectIdentity = ObjectIdentity
clCSSecTunConfig = _ClCSSecTunConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1)
)


class _ClCSSecTunEnable_Type(TruthValue):
    """Custom type clCSSecTunEnable based on TruthValue"""
    defaultValue = 2


_ClCSSecTunEnable_Type.__name__ = "TruthValue"
_ClCSSecTunEnable_Object = MibScalar
clCSSecTunEnable = _ClCSSecTunEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 1),
    _ClCSSecTunEnable_Type()
)
clCSSecTunEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSSecTunEnable.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunEnable.setDescription("This object specifies the status of secure tunnel mode on the controller. A value of 'true' indicates that, secure tunnel is enabled. A value of 'false' indicates that, secure tunnel is disabled.")


class _ClCSSecTunTlsGwFqdn_Type(SnmpAdminString):
    """Custom type clCSSecTunTlsGwFqdn based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSSecTunTlsGwFqdn_Type.__name__ = "SnmpAdminString"
_ClCSSecTunTlsGwFqdn_Object = MibScalar
clCSSecTunTlsGwFqdn = _ClCSSecTunTlsGwFqdn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 2),
    _ClCSSecTunTlsGwFqdn_Type()
)
clCSSecTunTlsGwFqdn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwFqdn.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwFqdn.setDescription("This object specifies the Fully Qualified Domain Name(FQDN) of the TLS Gateway with which secure tunnel is established.")
_ClCSSecTunTlsGwIpAddrType_Type = InetAddressType
_ClCSSecTunTlsGwIpAddrType_Object = MibScalar
clCSSecTunTlsGwIpAddrType = _ClCSSecTunTlsGwIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 3),
    _ClCSSecTunTlsGwIpAddrType_Type()
)
clCSSecTunTlsGwIpAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwIpAddrType.setDescription("This object specifies the TLS Gateway IP address type.")
_ClCSSecTunTlsGwIpAddr_Type = InetAddress
_ClCSSecTunTlsGwIpAddr_Object = MibScalar
clCSSecTunTlsGwIpAddr = _ClCSSecTunTlsGwIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 4),
    _ClCSSecTunTlsGwIpAddr_Type()
)
clCSSecTunTlsGwIpAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwIpAddr.setDescription("This object specifies the IP address of the TLS Gateway with which secure tunnel is established.")


class _ClCSSecTunTlsGwPort_Type(InetPortNumber):
    """Custom type clCSSecTunTlsGwPort based on InetPortNumber"""
    defaultValue = 0


_ClCSSecTunTlsGwPort_Type.__name__ = "InetPortNumber"
_ClCSSecTunTlsGwPort_Object = MibScalar
clCSSecTunTlsGwPort = _ClCSSecTunTlsGwPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 5),
    _ClCSSecTunTlsGwPort_Type()
)
clCSSecTunTlsGwPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwPort.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwPort.setDescription("This object specifies the TLS Gateway port number.")


class _ClCSSecTunPskId_Type(SnmpAdminString):
    """Custom type clCSSecTunPskId based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSSecTunPskId_Type.__name__ = "SnmpAdminString"
_ClCSSecTunPskId_Object = MibScalar
clCSSecTunPskId = _ClCSSecTunPskId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 6),
    _ClCSSecTunPskId_Type()
)
clCSSecTunPskId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSSecTunPskId.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunPskId.setDescription("This object specifies the PSK Id for the given WLC. Id along with clCSSecTunPskKey are used as part of secure tunnel setup with TLS gateway.")


class _ClCSSecTunPskKey_Type(SnmpAdminString):
    """Custom type clCSSecTunPskKey based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSSecTunPskKey_Type.__name__ = "SnmpAdminString"
_ClCSSecTunPskKey_Object = MibScalar
clCSSecTunPskKey = _ClCSSecTunPskKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 7),
    _ClCSSecTunPskKey_Type()
)
clCSSecTunPskKey.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSSecTunPskKey.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunPskKey.setDescription("This object specifies the key of the PSK cipher, which is used while setting up the secure tunnel with TLS gateway")


class _ClCSSecTunRadiusEnable_Type(TruthValue):
    """Custom type clCSSecTunRadiusEnable based on TruthValue"""
    defaultValue = 2


_ClCSSecTunRadiusEnable_Type.__name__ = "TruthValue"
_ClCSSecTunRadiusEnable_Object = MibScalar
clCSSecTunRadiusEnable = _ClCSSecTunRadiusEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 8),
    _ClCSSecTunRadiusEnable_Type()
)
clCSSecTunRadiusEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSSecTunRadiusEnable.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunRadiusEnable.setDescription("This object specifies the secure tunneling status of RADIUS traffic like Authentication and Accounting servers. A value of 'true' indicates that, RADIUS traffic on secure tunnel is enabled. A value of 'false' indicates that, RADIUS traffic on secure tunnel is disabled.")


class _ClCSSecTunSnmpTrapEnable_Type(TruthValue):
    """Custom type clCSSecTunSnmpTrapEnable based on TruthValue"""
    defaultValue = 2


_ClCSSecTunSnmpTrapEnable_Type.__name__ = "TruthValue"
_ClCSSecTunSnmpTrapEnable_Object = MibScalar
clCSSecTunSnmpTrapEnable = _ClCSSecTunSnmpTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 9),
    _ClCSSecTunSnmpTrapEnable_Type()
)
clCSSecTunSnmpTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSSecTunSnmpTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunSnmpTrapEnable.setDescription("This object specifies the secure tunneling trap is enabled or disabled. A value of 'true' indicates that secure tunnel status trap is enabled. A value of 'false' indicates that secure tunnel status trap is disabled.")
_CLCSSecTunStaticNetworkTable_Object = MibTable
cLCSSecTunStaticNetworkTable = _CLCSSecTunStaticNetworkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 10)
)
if mibBuilder.loadTexts:
    cLCSSecTunStaticNetworkTable.setStatus("current")
if mibBuilder.loadTexts:
    cLCSSecTunStaticNetworkTable.setDescription("This table represents static Networks configured for Secure tunneling of it's traffic. This is the explicit way of configuration to send traffic of a given network over TLS secure tunnel")
_CLCSSecTunStaticNetworkEntry_Object = MibTableRow
cLCSSecTunStaticNetworkEntry = _CLCSSecTunStaticNetworkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 10, 1)
)
cLCSSecTunStaticNetworkEntry.setIndexNames(
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLSCSecTunNetworkIPAddressType"),
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLSCSecTunNetworkIPAddress"),
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLSCSecTunNetworkIPNetmaskType"),
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLSCSecTunNetworkIPNetmask"),
)
if mibBuilder.loadTexts:
    cLCSSecTunStaticNetworkEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLCSSecTunStaticNetworkEntry.setDescription("Each entry in this table represents the attributes of secure tunnel network.")
_CLSCSecTunNetworkIPAddressType_Type = InetAddressType
_CLSCSecTunNetworkIPAddressType_Object = MibTableColumn
cLSCSecTunNetworkIPAddressType = _CLSCSecTunNetworkIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 10, 1, 1),
    _CLSCSecTunNetworkIPAddressType_Type()
)
cLSCSecTunNetworkIPAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLSCSecTunNetworkIPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLSCSecTunNetworkIPAddressType.setDescription("This object specifies the IP address type of cLSCSecTunNetworkIPAddress.")
_CLSCSecTunNetworkIPAddress_Type = InetAddress
_CLSCSecTunNetworkIPAddress_Object = MibTableColumn
cLSCSecTunNetworkIPAddress = _CLSCSecTunNetworkIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 10, 1, 2),
    _CLSCSecTunNetworkIPAddress_Type()
)
cLSCSecTunNetworkIPAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLSCSecTunNetworkIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLSCSecTunNetworkIPAddress.setDescription("This object specifies the IP address or subnet of the network to be added for secure tunneling")
_CLSCSecTunNetworkIPNetmaskType_Type = InetAddressType
_CLSCSecTunNetworkIPNetmaskType_Object = MibTableColumn
cLSCSecTunNetworkIPNetmaskType = _CLSCSecTunNetworkIPNetmaskType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 10, 1, 3),
    _CLSCSecTunNetworkIPNetmaskType_Type()
)
cLSCSecTunNetworkIPNetmaskType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLSCSecTunNetworkIPNetmaskType.setStatus("current")
if mibBuilder.loadTexts:
    cLSCSecTunNetworkIPNetmaskType.setDescription("This object specifies IP netmask type of cLSCSecTunNetworkIPNetmask.")
_CLSCSecTunNetworkIPNetmask_Type = InetAddress
_CLSCSecTunNetworkIPNetmask_Object = MibTableColumn
cLSCSecTunNetworkIPNetmask = _CLSCSecTunNetworkIPNetmask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 10, 1, 4),
    _CLSCSecTunNetworkIPNetmask_Type()
)
cLSCSecTunNetworkIPNetmask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLSCSecTunNetworkIPNetmask.setStatus("current")
if mibBuilder.loadTexts:
    cLSCSecTunNetworkIPNetmask.setDescription("This object specifies the IP netmask of the network added for secure tunneling.")
_CLSCSecTunNetworkRowStatus_Type = RowStatus
_CLSCSecTunNetworkRowStatus_Object = MibTableColumn
cLSCSecTunNetworkRowStatus = _CLSCSecTunNetworkRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 1, 10, 1, 5),
    _CLSCSecTunNetworkRowStatus_Type()
)
cLSCSecTunNetworkRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLSCSecTunNetworkRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLSCSecTunNetworkRowStatus.setDescription("This object specifies status column for this row and used to create and delete specific instances of rows in this table.")
_ClCSSecTunInfo_ObjectIdentity = ObjectIdentity
clCSSecTunInfo = _ClCSSecTunInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2)
)


class _ClCSSecTunCurrentState_Type(Integer32):
    """Custom type clCSSecTunCurrentState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("secureTunnelDown", 1),
          ("secureTunnelUp", 2))
    )


_ClCSSecTunCurrentState_Type.__name__ = "Integer32"
_ClCSSecTunCurrentState_Object = MibScalar
clCSSecTunCurrentState = _ClCSSecTunCurrentState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 1),
    _ClCSSecTunCurrentState_Type()
)
clCSSecTunCurrentState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clCSSecTunCurrentState.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunCurrentState.setDescription("This object represents the current state of the secure tunnel. secureTunnelDown(1): This value indicates that secure tunnel is down. secureTunnelUp(2): This values indicates that secure tunnel is up.")
_ClCSSecTunTlsGwIpAddrInUseType_Type = InetAddressType
_ClCSSecTunTlsGwIpAddrInUseType_Object = MibScalar
clCSSecTunTlsGwIpAddrInUseType = _ClCSSecTunTlsGwIpAddrInUseType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 2),
    _ClCSSecTunTlsGwIpAddrInUseType_Type()
)
clCSSecTunTlsGwIpAddrInUseType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwIpAddrInUseType.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwIpAddrInUseType.setDescription("This objects represents the TLS Gateway IP address type")
_ClCSSecTunTlsGwIpInUseAddr_Type = InetAddress
_ClCSSecTunTlsGwIpInUseAddr_Object = MibScalar
clCSSecTunTlsGwIpInUseAddr = _ClCSSecTunTlsGwIpInUseAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 3),
    _ClCSSecTunTlsGwIpInUseAddr_Type()
)
clCSSecTunTlsGwIpInUseAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwIpInUseAddr.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunTlsGwIpInUseAddr.setDescription("This object represents the IP address of the TLS Gateway which is currently in-use. User can configure FQDN or IP address for TLS Gateway. The preference is to resolve the FQDN and get the IP address, if that fails it will use the statically configured IP address.")
_ClCSSecTunInnerIpAddrType_Type = InetAddressType
_ClCSSecTunInnerIpAddrType_Object = MibScalar
clCSSecTunInnerIpAddrType = _ClCSSecTunInnerIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 4),
    _ClCSSecTunInnerIpAddrType_Type()
)
clCSSecTunInnerIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clCSSecTunInnerIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunInnerIpAddrType.setDescription("This objects represents the IP address type of the TLS client.")
_ClCSSecTunInnerIpAddr_Type = InetAddress
_ClCSSecTunInnerIpAddr_Object = MibScalar
clCSSecTunInnerIpAddr = _ClCSSecTunInnerIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 5),
    _ClCSSecTunInnerIpAddr_Type()
)
clCSSecTunInnerIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clCSSecTunInnerIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunInnerIpAddr.setDescription("This object represents the inner IP address of the TLS client on the controller. This IP is issued by TLS gateway as part of the secure tunnel setup and informed to TLS client as config update.")


class _ClCSSecTunTLSClientProcState_Type(Integer32):
    """Custom type clCSSecTunTLSClientProcState based on Integer32"""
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
        *(("tlscProcDown", 1),
          ("tlscProcInProg", 2),
          ("tlscProcUp", 3),
          ("tlscProcReStart", 4))
    )


_ClCSSecTunTLSClientProcState_Type.__name__ = "Integer32"
_ClCSSecTunTLSClientProcState_Object = MibScalar
clCSSecTunTLSClientProcState = _ClCSSecTunTLSClientProcState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 6),
    _ClCSSecTunTLSClientProcState_Type()
)
clCSSecTunTLSClientProcState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clCSSecTunTLSClientProcState.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunTLSClientProcState.setDescription("This object represents the state of the TLS Client process. TLS Client process is responsible in establishing TLS tunnel with the Gateway. It encapsulates the data packets before sending them to the Gateway over the tunnel. tlscProcDown(1): This value indicates that the process is down, tlscProcInProg(2): This value indicates that the process is just coming up and is in-progress. tlscProcUp(3): This value indicates that the process is up and running. tlscProcReStart(4): This value indicates that the process is in restart.")
_CLCSSecTunRouteTable_Object = MibTable
cLCSSecTunRouteTable = _CLCSSecTunRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 7)
)
if mibBuilder.loadTexts:
    cLCSSecTunRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cLCSSecTunRouteTable.setDescription("This table represents the routes for various devices and networks currently managed by the secure tunnel module for tunneling of the management traffic. Plumbing and deletion of the routes to linux occurs based on the tunnel state changes.")
_CLCSSecTunRouteEntry_Object = MibTableRow
cLCSSecTunRouteEntry = _CLCSSecTunRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 7, 1)
)
cLCSSecTunRouteEntry.setIndexNames(
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLSCSecTunRouteIPAddressType"),
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLSCSecTunRouteIPAddress"),
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLSCSecTunRouteNetmaskType"),
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLSCSecTunRouteNetmask"),
)
if mibBuilder.loadTexts:
    cLCSSecTunRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLCSSecTunRouteEntry.setDescription("Each entry in this table represents attributes needed for adding a route for secure tunneling")
_CLSCSecTunRouteIPAddressType_Type = InetAddressType
_CLSCSecTunRouteIPAddressType_Object = MibTableColumn
cLSCSecTunRouteIPAddressType = _CLSCSecTunRouteIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 7, 1, 1),
    _CLSCSecTunRouteIPAddressType_Type()
)
cLSCSecTunRouteIPAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLSCSecTunRouteIPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLSCSecTunRouteIPAddressType.setDescription("This object represents the IP address type of cLSCSecTunRouteIPAddress.")
_CLSCSecTunRouteIPAddress_Type = InetAddress
_CLSCSecTunRouteIPAddress_Object = MibTableColumn
cLSCSecTunRouteIPAddress = _CLSCSecTunRouteIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 7, 1, 2),
    _CLSCSecTunRouteIPAddress_Type()
)
cLSCSecTunRouteIPAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLSCSecTunRouteIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLSCSecTunRouteIPAddress.setDescription("This object represents the IP address or subnet of the route to be added for secure tunneling")
_CLSCSecTunRouteNetmaskType_Type = InetAddressType
_CLSCSecTunRouteNetmaskType_Object = MibTableColumn
cLSCSecTunRouteNetmaskType = _CLSCSecTunRouteNetmaskType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 7, 1, 3),
    _CLSCSecTunRouteNetmaskType_Type()
)
cLSCSecTunRouteNetmaskType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLSCSecTunRouteNetmaskType.setStatus("current")
if mibBuilder.loadTexts:
    cLSCSecTunRouteNetmaskType.setDescription("This object represents IP netmask type of cLSCSecTunNetworkIPNetmask.")
_CLSCSecTunRouteNetmask_Type = InetAddress
_CLSCSecTunRouteNetmask_Object = MibTableColumn
cLSCSecTunRouteNetmask = _CLSCSecTunRouteNetmask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 7, 1, 4),
    _CLSCSecTunRouteNetmask_Type()
)
cLSCSecTunRouteNetmask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLSCSecTunRouteNetmask.setStatus("current")
if mibBuilder.loadTexts:
    cLSCSecTunRouteNetmask.setDescription("This object represents the IP netmask of the route to be added for secure tunneling.")
_CLSCSecTunRouteTableRowStatus_Type = Unsigned32
_CLSCSecTunRouteTableRowStatus_Object = MibTableColumn
cLSCSecTunRouteTableRowStatus = _CLSCSecTunRouteTableRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 4, 2, 7, 1, 5),
    _CLSCSecTunRouteTableRowStatus_Type()
)
cLSCSecTunRouteTableRowStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLSCSecTunRouteTableRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLSCSecTunRouteTableRowStatus.setDescription("This object specifies the entry status of this conceptual row.")
_ClCSWebhookGlobalObjects_ObjectIdentity = ObjectIdentity
clCSWebhookGlobalObjects = _ClCSWebhookGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 5)
)


class _ClCSWebhookUrl_Type(SnmpAdminString):
    """Custom type clCSWebhookUrl based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSWebhookUrl_Type.__name__ = "SnmpAdminString"
_ClCSWebhookUrl_Object = MibScalar
clCSWebhookUrl = _ClCSWebhookUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 5, 1),
    _ClCSWebhookUrl_Type()
)
clCSWebhookUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSWebhookUrl.setStatus("current")
if mibBuilder.loadTexts:
    clCSWebhookUrl.setDescription("This object specifies the URL for the webhook server")


class _ClCSWebhookAuthToken_Type(SnmpAdminString):
    """Custom type clCSWebhookAuthToken based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClCSWebhookAuthToken_Type.__name__ = "SnmpAdminString"
_ClCSWebhookAuthToken_Object = MibScalar
clCSWebhookAuthToken = _ClCSWebhookAuthToken_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 5, 2),
    _ClCSWebhookAuthToken_Type()
)
clCSWebhookAuthToken.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSWebhookAuthToken.setStatus("current")
if mibBuilder.loadTexts:
    clCSWebhookAuthToken.setDescription("This object specifies the authentication token of the webhook server.")


class _ClCSWebhookEnable_Type(TruthValue):
    """Custom type clCSWebhookEnable based on TruthValue"""
    defaultValue = 2


_ClCSWebhookEnable_Type.__name__ = "TruthValue"
_ClCSWebhookEnable_Object = MibScalar
clCSWebhookEnable = _ClCSWebhookEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 5, 3),
    _ClCSWebhookEnable_Type()
)
clCSWebhookEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSWebhookEnable.setStatus("current")
if mibBuilder.loadTexts:
    clCSWebhookEnable.setDescription("This object specifies the state of the controller telemetry data externalization to the webhook server. A value of 'true' indicates that externalization to the webhook server is enabled. A value of 'false' indicates that externalization to the webhook server is disabled")


class _ClCSWebhookOnchangeEnable_Type(TruthValue):
    """Custom type clCSWebhookOnchangeEnable based on TruthValue"""
    defaultValue = 2


_ClCSWebhookOnchangeEnable_Type.__name__ = "TruthValue"
_ClCSWebhookOnchangeEnable_Object = MibScalar
clCSWebhookOnchangeEnable = _ClCSWebhookOnchangeEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 5, 4),
    _ClCSWebhookOnchangeEnable_Type()
)
clCSWebhookOnchangeEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSWebhookOnchangeEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSWebhookOnchangeEnable.setDescription("This object specifies the type of telemetry data that will be externalized. The type can be bulk or onChange. With onChange enabled, the server will receive only the change in data. With onChange disabled, the server will receive the entire dataset(bulk) A value of 'true' indicates that onchange is enabled. A value of 'false' indicates that onChange is disabled. clCSWebhookOnchangeEnable object is superseded by clCSWebhookChannelOnChangeMode.")


class _ClCSWebhookSyncInterval_Type(Integer32):
    """Custom type clCSWebhookSyncInterval based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("fixed", 1),
          ("adaptive", 2))
    )


_ClCSWebhookSyncInterval_Type.__name__ = "Integer32"
_ClCSWebhookSyncInterval_Object = MibScalar
clCSWebhookSyncInterval = _ClCSWebhookSyncInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 5, 5),
    _ClCSWebhookSyncInterval_Type()
)
clCSWebhookSyncInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSWebhookSyncInterval.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSWebhookSyncInterval.setDescription("This object specifies the frequency at which the telemetry data would be received at the webhook server. A value of fixed will provide data once in every 5 minutes A value of adaptive will provide data once in 30 seconds clCSWebhookSyncInterval object is superseded by clCSWebhookChannelSyncInterval .")


class _ClCSWebhookSubscriptionAction_Type(Integer32):
    """Custom type clCSWebhookSubscriptionAction based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("add", 1),
          ("remove", 2))
    )


_ClCSWebhookSubscriptionAction_Type.__name__ = "Integer32"
_ClCSWebhookSubscriptionAction_Object = MibScalar
clCSWebhookSubscriptionAction = _ClCSWebhookSubscriptionAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 5, 6),
    _ClCSWebhookSubscriptionAction_Type()
)
clCSWebhookSubscriptionAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSWebhookSubscriptionAction.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSWebhookSubscriptionAction.setDescription("This object specifies the possible modifications to the data content in the telemetry stream sent to the webhook server. add - will add the channel to the telemetry stream remove - will remove the channel from the telemetry stream clCSWebhookSubscriptionAction object is superseded by clCSWebhookChannelRowStatus.")


class _ClCSWebhookSubscriptionTopic_Type(Bits):
    """Custom type clCSWebhookSubscriptionTopic based on Bits"""
    namedValues = NamedValues(
        *(("system", 0),
          ("network", 1),
          ("client", 2),
          ("ap", 3),
          ("rogue", 4),
          ("interferer", 5),
          ("mapserver", 6))
    )

_ClCSWebhookSubscriptionTopic_Type.__name__ = "Bits"
_ClCSWebhookSubscriptionTopic_Object = MibScalar
clCSWebhookSubscriptionTopic = _ClCSWebhookSubscriptionTopic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 5, 7),
    _ClCSWebhookSubscriptionTopic_Type()
)
clCSWebhookSubscriptionTopic.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clCSWebhookSubscriptionTopic.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSWebhookSubscriptionTopic.setDescription("This object specifies the channels that can be modified in the telemetry data stream that is sent to the webhook server. The user can configure a channel from the given enums system(0) - Configures the system channel network(1) - Configures the network channel client(2) - Configures the client channel ap(3) - Configures the AP channel rogue(4) - Configures the rogue channel interferer(5) - Configures the interferer channel mapserver(6) - Configures the mapserver channel clCSWebhookSubscriptionTopic object is superseded by clCSWebhookChannelName.")


class _CLCSWebhookResetSubscriptions_Type(TruthValue):
    """Custom type cLCSWebhookResetSubscriptions based on TruthValue"""
    defaultValue = 2


_CLCSWebhookResetSubscriptions_Type.__name__ = "TruthValue"
_CLCSWebhookResetSubscriptions_Object = MibScalar
cLCSWebhookResetSubscriptions = _CLCSWebhookResetSubscriptions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 5, 8),
    _CLCSWebhookResetSubscriptions_Type()
)
cLCSWebhookResetSubscriptions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLCSWebhookResetSubscriptions.setStatus("current")
if mibBuilder.loadTexts:
    cLCSWebhookResetSubscriptions.setDescription("This object specfies the option to reset webhook channel subscriptions to defaults. A value of 'true' indicates that subscriptions are reset. A value of 'false' indicates that subscriptions are not reset. User can only set the value 'true'. Read on this object always returns the value 'false'.")
_ClCSWebhookTableObjects_ObjectIdentity = ObjectIdentity
clCSWebhookTableObjects = _ClCSWebhookTableObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 6)
)
_CLCSWebhookChannelTable_Object = MibTable
cLCSWebhookChannelTable = _CLCSWebhookChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cLCSWebhookChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cLCSWebhookChannelTable.setDescription("This table represents Webhook subscription channel related configurations.")
_CLCSWebhookChannelEntry_Object = MibTableRow
cLCSWebhookChannelEntry = _CLCSWebhookChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 6, 1, 1)
)
cLCSWebhookChannelEntry.setIndexNames(
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookChannelName"),
)
if mibBuilder.loadTexts:
    cLCSWebhookChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLCSWebhookChannelEntry.setDescription("Each entry in this table represents and includes the attributes needed for subscribing a webhook channel")
_ClCSWebhookChannelName_Type = SnmpAdminString
_ClCSWebhookChannelName_Object = MibTableColumn
clCSWebhookChannelName = _ClCSWebhookChannelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 6, 1, 1, 1),
    _ClCSWebhookChannelName_Type()
)
clCSWebhookChannelName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clCSWebhookChannelName.setStatus("current")
if mibBuilder.loadTexts:
    clCSWebhookChannelName.setDescription("This object specifies the webhook channel name to subscribe/unsubscribe/set sync interval/set on-change mode based on the value of respective objects. 'ap': This value indicates aps channel. 'ap-fra': This value indicates ap-fra channel. 'ap-capwap': This value indicates ap-capwap channel. 'ap-channel': This value indicates ap-channel channel. 'ap-fra-sensor': This value indicates ap-fra-sensor channel. 'ap-interface-stats': This value indicates ap-interface-stats channel. 'ap-inventory': This value indicates ap-inventory channel. 'ap-network-stats': This value indicates ap-network-stats channel. 'ap-reports': This value indicates ap-reports channel. 'ap-rf': This value indicates ap-rf channel. 'ap-rf-neighbors': This value indicates ap-rf-neighbors channel. 'ap-rf-stats': This value indicates ap-rf-stats channel. 'ap-events': This value indicates ap-events channel. 'ap-system': This value indicates ap-system channel. 'cdp': This value indicates cdp channel. 'client-app-stats': This value indicates client-app-stats channel. 'client-mobility-stats': This value indicates client-mobility-stats channel. 'client-network-stats': This value indicates client-network-stats channel. 'client-policies': This value indicates client-policies channel. 'client-reports': This value indicates client-reports channel. 'client-rf-measurements': This value indicates client-rf-measurements channel. 'client-traffic-measurements': This value indicates client-traffic-measurements channel. 'client-wireless-stats': This value indicates client-wireless-stats channel. 'client-dns-reports': This value indicates client-dns-reports channel. 'client-events': This value indicates client-events channel. 'client': This value indicates clients channel. 'dhcp': This value indicates dhcp channel. 'eogre': This value indicates eogre channel. 'fabric': This value indicates fabric channel. 'interferers': This value indicates interferers channel. 'licensing': This value indicates licensing channel. 'mobility': This value indicates mobility channel. 'ndp': This value indicates ndp channel. 'radius-events': This value indicates radius-events channel. 'radius': This value indicates radius channel. 'redundancy-events': This value indicates redundancy-events channel. 'redundancy': This value indicates redundancy channel. 'rogues': This value indicates rogues channel. 'system-core-stats': This value indicates system-core-stats channel. 'system-dataplane-stats': This value indicates system-dataplane-stats channel. 'system-general-stats': This value indicates system-general-stats channel. 'system-port-stats': This value indicates system-port-stats channel. 'system-process-stats': This value indicates system-process-stats channel. 'tacacs': This value indicates tacacs channel.")


class _ClCSWebhookChannelSyncInterval_Type(Integer32):
    """Custom type clCSWebhookChannelSyncInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(15,
              30,
              60,
              300)
        )
    )
    namedValues = NamedValues(
        *(("fifteen", 15),
          ("thirty", 30),
          ("sixty", 60),
          ("threehundred", 300))
    )


_ClCSWebhookChannelSyncInterval_Type.__name__ = "Integer32"
_ClCSWebhookChannelSyncInterval_Object = MibTableColumn
clCSWebhookChannelSyncInterval = _ClCSWebhookChannelSyncInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 6, 1, 1, 2),
    _ClCSWebhookChannelSyncInterval_Type()
)
clCSWebhookChannelSyncInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clCSWebhookChannelSyncInterval.setStatus("current")
if mibBuilder.loadTexts:
    clCSWebhookChannelSyncInterval.setUnits("Seconds")
if mibBuilder.loadTexts:
    clCSWebhookChannelSyncInterval.setDescription("This object specifies the webhook channel sync interval. fifteen(15): This value indicates 15 sec interval thirty(30): This value indicates 30 sec interval sixty(60): This value indicates 60 sec interval threehundred(300): This value indicates 300 sec interval.")
_ClCSWebhookChannelOnChangeMode_Type = TruthValue
_ClCSWebhookChannelOnChangeMode_Object = MibTableColumn
clCSWebhookChannelOnChangeMode = _ClCSWebhookChannelOnChangeMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 6, 1, 1, 3),
    _ClCSWebhookChannelOnChangeMode_Type()
)
clCSWebhookChannelOnChangeMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clCSWebhookChannelOnChangeMode.setStatus("current")
if mibBuilder.loadTexts:
    clCSWebhookChannelOnChangeMode.setDescription("This object specifies the value of on-change mode of a webhook server channel. A value of 'true' indicates that only changed data will be synced. A value of 'false' indicates that all the data present in DB will be synced.")
_ClCSWebhookChannelRowStatus_Type = RowStatus
_ClCSWebhookChannelRowStatus_Object = MibTableColumn
clCSWebhookChannelRowStatus = _ClCSWebhookChannelRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 6, 1, 1, 4),
    _ClCSWebhookChannelRowStatus_Type()
)
clCSWebhookChannelRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clCSWebhookChannelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clCSWebhookChannelRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_ClCSFilterChanTableObjects_ObjectIdentity = ObjectIdentity
clCSFilterChanTableObjects = _ClCSFilterChanTableObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7)
)
_CLCSTelemetryFCTable_Object = MibTable
cLCSTelemetryFCTable = _CLCSTelemetryFCTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cLCSTelemetryFCTable.setStatus("current")
if mibBuilder.loadTexts:
    cLCSTelemetryFCTable.setDescription("This table represents telemetry filter channel related configurations. Filter channel is a user created channel which uses filters added by user to externalize the data.")
_CLCSTelemetryFCEntry_Object = MibTableRow
cLCSTelemetryFCEntry = _CLCSTelemetryFCEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 1, 1)
)
cLCSTelemetryFCEntry.setIndexNames(
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSTelemetryFCName"),
)
if mibBuilder.loadTexts:
    cLCSTelemetryFCEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLCSTelemetryFCEntry.setDescription("Each entry in this table represents the attributes needed for managing a filter channel.")
_ClCSTelemetryFCName_Type = SnmpAdminString
_ClCSTelemetryFCName_Object = MibTableColumn
clCSTelemetryFCName = _ClCSTelemetryFCName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 1, 1, 1),
    _ClCSTelemetryFCName_Type()
)
clCSTelemetryFCName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clCSTelemetryFCName.setStatus("current")
if mibBuilder.loadTexts:
    clCSTelemetryFCName.setDescription("This object specifies the name of filter channel.")
_ClCSTelemetryFCParent_Type = SnmpAdminString
_ClCSTelemetryFCParent_Object = MibTableColumn
clCSTelemetryFCParent = _ClCSTelemetryFCParent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 1, 1, 2),
    _ClCSTelemetryFCParent_Type()
)
clCSTelemetryFCParent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clCSTelemetryFCParent.setStatus("current")
if mibBuilder.loadTexts:
    clCSTelemetryFCParent.setDescription("This object specifies the name of parent channel to which the filter channel belongs. Parent channel should be a static channel.")


class _ClCSTelemetryFCSubStatus_Type(Integer32):
    """Custom type clCSTelemetryFCSubStatus based on Integer32"""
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
        *(("none", 1),
          ("assurance", 2),
          ("webhook", 3))
    )


_ClCSTelemetryFCSubStatus_Type.__name__ = "Integer32"
_ClCSTelemetryFCSubStatus_Object = MibTableColumn
clCSTelemetryFCSubStatus = _ClCSTelemetryFCSubStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 1, 1, 3),
    _ClCSTelemetryFCSubStatus_Type()
)
clCSTelemetryFCSubStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clCSTelemetryFCSubStatus.setStatus("current")
if mibBuilder.loadTexts:
    clCSTelemetryFCSubStatus.setDescription("This object represents whether the filter channel is subscribed or not. none(1): This value indicates that filter channel is not subscribed. assurance(2): This value indicates that filter channel is subscribed to assurance. webhook(3): This value indicates that filter channel is subscribed to webhook.")


class _ClCSTelemetryFCFilterCount_Type(Unsigned32):
    """Custom type clCSTelemetryFCFilterCount based on Unsigned32"""
    defaultValue = 0


_ClCSTelemetryFCFilterCount_Type.__name__ = "Unsigned32"
_ClCSTelemetryFCFilterCount_Object = MibTableColumn
clCSTelemetryFCFilterCount = _ClCSTelemetryFCFilterCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 1, 1, 4),
    _ClCSTelemetryFCFilterCount_Type()
)
clCSTelemetryFCFilterCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clCSTelemetryFCFilterCount.setStatus("current")
if mibBuilder.loadTexts:
    clCSTelemetryFCFilterCount.setDescription("This object represents the number of filters configured on this filter channel.")
_ClCSTelemetryFCRowStatus_Type = RowStatus
_ClCSTelemetryFCRowStatus_Object = MibTableColumn
clCSTelemetryFCRowStatus = _ClCSTelemetryFCRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 1, 1, 5),
    _ClCSTelemetryFCRowStatus_Type()
)
clCSTelemetryFCRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clCSTelemetryFCRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clCSTelemetryFCRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLCSTelemetryFCFilterTable_Object = MibTable
cLCSTelemetryFCFilterTable = _CLCSTelemetryFCFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cLCSTelemetryFCFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cLCSTelemetryFCFilterTable.setDescription("This table represents all the filters configured on the filter channels.")
_CLCSTelemetryFCFilterEntry_Object = MibTableRow
cLCSTelemetryFCFilterEntry = _CLCSTelemetryFCFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 2, 1)
)
cLCSTelemetryFCFilterEntry.setIndexNames(
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSTelemetryFCName"),
    (0, "CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSTelemetryFCFilter"),
)
if mibBuilder.loadTexts:
    cLCSTelemetryFCFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLCSTelemetryFCFilterEntry.setDescription("Each entry in this table represents the attributes needed for managing the filters of a perticular filter channel")
_ClCSTelemetryFCFilter_Type = SnmpAdminString
_ClCSTelemetryFCFilter_Object = MibTableColumn
clCSTelemetryFCFilter = _ClCSTelemetryFCFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 2, 1, 1),
    _ClCSTelemetryFCFilter_Type()
)
clCSTelemetryFCFilter.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clCSTelemetryFCFilter.setStatus("current")
if mibBuilder.loadTexts:
    clCSTelemetryFCFilter.setDescription("This object specifies the filters of a given filter channel. Filter channel extracts the data from parent channel based on the provided filters.")
_ClCSTelemetryFCFilterRowStatus_Type = RowStatus
_ClCSTelemetryFCFilterRowStatus_Object = MibTableColumn
clCSTelemetryFCFilterRowStatus = _ClCSTelemetryFCFilterRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 1, 7, 2, 1, 2),
    _ClCSTelemetryFCFilterRowStatus_Type()
)
clCSTelemetryFCFilterRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clCSTelemetryFCFilterRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clCSTelemetryFCFilterRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_ClCSMIBConform_ObjectIdentity = ObjectIdentity
clCSMIBConform = _ClCSMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2)
)
_ClCSMIBCompliances_ObjectIdentity = ObjectIdentity
clCSMIBCompliances = _ClCSMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 1)
)
_ClCSMIBGroups_ObjectIdentity = ObjectIdentity
clCSMIBGroups = _ClCSMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2)
)

# Managed Objects groups

clCSNAServerConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 1)
)
clCSNAServerConfigGroup.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerUrl"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerIdToken"))
)
if mibBuilder.loadTexts:
    clCSNAServerConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    clCSNAServerConfigGroup.setDescription("This collection of objects represent the configuration of server on the controller to be passed to an LWAPP AP.")

clCSNAGlobalConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 2)
)
clCSNAGlobalConfigGroup.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulSSID"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulAuthType"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulEapType"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulUsername"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulPassword"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulPsk"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulPskMode"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAASIEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNADiffSyncEnable"))
)
if mibBuilder.loadTexts:
    clCSNAGlobalConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSNAGlobalConfigGroup.setDescription("This collection of objects represent the configuration of Network Assuranceon the controller to be passed to an LWAPP AP.")

clCSCMXServerConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 3)
)
clCSCMXServerConfigGroup.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXServerUrl"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXServerIdToken"))
)
if mibBuilder.loadTexts:
    clCSCMXServerConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    clCSCMXServerConfigGroup.setDescription("This collection of objects represent the configuration of Connected Mobility Experience (CMX) server on the controller to be passed to an LWAPP AP.")

clCSCMXConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 4)
)
clCSCMXConfigGroup.setObjects(
    ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXEnable")
)
if mibBuilder.loadTexts:
    clCSCMXConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSCMXConfigGroup.setDescription("This collection of objects represent the configuration for Connected Mobility Experience (CMX) on the controller to be passed to an LWAPP AP. clCSCMXConfigGroup object is superseded by clCSCMXConfigGroupRev1.")

clCSDxConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 5)
)
clCSDxConfigGroup.setObjects(
    ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSDxMode")
)
if mibBuilder.loadTexts:
    clCSDxConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    clCSDxConfigGroup.setDescription("This collection of objects represent the configuration for data externalization(dx) on the controller to be passed to an LWAPP AP.")

clCSNATrapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 6)
)
clCSNATrapGroup.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorLradMacAddr"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorStatus"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorErrCode"))
)
if mibBuilder.loadTexts:
    clCSNATrapGroup.setStatus("current")
if mibBuilder.loadTexts:
    clCSNATrapGroup.setDescription("This collection of objects represent the trap configuration of NA sent by the agent to a network management station.")

clCSSecTunConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 8)
)
clCSSecTunConfigGroup.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunTlsGwFqdn"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunTlsGwIpAddrType"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunTlsGwIpAddr"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunTlsGwPort"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunPskId"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunPskKey"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunRadiusEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunSnmpTrapEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLSCSecTunNetworkRowStatus"))
)
if mibBuilder.loadTexts:
    clCSSecTunConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunConfigGroup.setDescription("This collection of objects represent the secure Tunnel configuration.")

clCSSecTunInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 9)
)
clCSSecTunInfoGroup.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunCurrentState"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunTlsGwIpAddrInUseType"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunTlsGwIpInUseAddr"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunInnerIpAddrType"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunInnerIpAddr"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunTLSClientProcState"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLSCSecTunRouteTableRowStatus"))
)
if mibBuilder.loadTexts:
    clCSSecTunInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    clCSSecTunInfoGroup.setDescription("This collection of objects represent the secure Tunnel information.")

clCSNAGlobalConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 11)
)
clCSNAGlobalConfigGroupRev1.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulSSID"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulAuthType"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulEapType"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulUsername"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulPassword"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulPsk"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulPskMode"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerOnchangeEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerSyncInterval"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerSubscriptionAction"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerSubscriptionTopic"))
)
if mibBuilder.loadTexts:
    clCSNAGlobalConfigGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSNAGlobalConfigGroupRev1.setDescription("This collection of objects represent the configuration of Network Assuranceon the controller to be passed to a Network Assurance Server. clCSNAGlobalConfigGroupRev1 object is superseded by clCSNAGlobalConfigGroupRev2.")

clCSNAGlobalConfigGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 12)
)
clCSNAGlobalConfigGroupRev2.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulSSID"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulAuthType"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulEapType"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulUsername"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulPassword"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulPsk"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorBackhaulPskMode"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerChannelSyncInterval"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerChannelOnChangeMode"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerChannelRowStatus"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerIsFilterChannel"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLCSNAServerResetSubscriptions"))
)
if mibBuilder.loadTexts:
    clCSNAGlobalConfigGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    clCSNAGlobalConfigGroupRev2.setDescription("This collection of objects represent the configuration of network assurance on the controller to be passed to a network assurance server.")

clCSWebhookConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 13)
)
clCSWebhookConfigGroup.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookUrl"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookAuthToken"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookOnchangeEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookSyncInterval"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookSubscriptionAction"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookSubscriptionTopic"))
)
if mibBuilder.loadTexts:
    clCSWebhookConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    clCSWebhookConfigGroup.setDescription("This collection of objects represent the configuration of a webhook server to receive telemetry data from the controller clCSWebhookConfigGroup object is superseded by clCSWebhookConfigGroupRev1.")

clCSWebhookConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 14)
)
clCSWebhookConfigGroupRev1.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookUrl"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookAuthToken"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookChannelSyncInterval"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookChannelOnChangeMode"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookChannelRowStatus"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "cLCSWebhookResetSubscriptions"))
)
if mibBuilder.loadTexts:
    clCSWebhookConfigGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    clCSWebhookConfigGroupRev1.setDescription("This collection of objects represent the configuration of a webhook server to receive telemetry data from the controller")

clCSCMXConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 15)
)
clCSCMXConfigGroupRev1.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXEnable"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXOnPremisesEnable"))
)
if mibBuilder.loadTexts:
    clCSCMXConfigGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    clCSCMXConfigGroupRev1.setDescription("This collection of objects represent the configuration for Connected Mobility Experience (CMX) on the controller to be passed to an LWAPP AP.")

clCSTelemetryConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 16)
)
clCSTelemetryConfigGroup.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSTelemetryFCParent"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSTelemetryFCSubStatus"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSTelemetryFCFilterCount"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSTelemetryFCRowStatus"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSTelemetryFCFilterRowStatus"))
)
if mibBuilder.loadTexts:
    clCSTelemetryConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    clCSTelemetryConfigGroup.setDescription("This collection of objects represent the configuration of telemetry filter channels.")


# Notification objects

clCSNASensorNotReachableDevStatus = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 0, 0, 1)
)
clCSNASensorNotReachableDevStatus.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorLradMacAddr"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorStatus"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorErrCode"))
)
if mibBuilder.loadTexts:
    clCSNASensorNotReachableDevStatus.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clCSNASensorNotReachableDevStatus.setDescription("This object is used to send a trap whenever the device status moves out of compliance with respect to smart-licensing")

clCSSecTunStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 0, 1, 1)
)
clCSSecTunStateChange.setObjects(
    ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunCurrentState")
)
if mibBuilder.loadTexts:
    clCSSecTunStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clCSSecTunStateChange.setDescription("This object is used to send secure tunnel status change.")


# Notifications groups

clCSNASensorTrapGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 7)
)
clCSNASensorTrapGroup.setObjects(
    ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorNotReachableDevStatus")
)
if mibBuilder.loadTexts:
    clCSNASensorTrapGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clCSNASensorTrapGroup.setDescription("This supplemental collection of objects represents the NA related notifications sent by the agent to a network management station.")

clCSSecTunNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 2, 10)
)
clCSSecTunNotifsGroup.setObjects(
    ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunStateChange")
)
if mibBuilder.loadTexts:
    clCSSecTunNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clCSSecTunNotifsGroup.setDescription("This supplemental collection of objects represents the Secure Tunnel related notifications sent by the agent to a network management station.")


# Agent capabilities


# Module compliance

clCSMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 1, 1)
)
clCSMIBCompliance.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAGlobalConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXServerConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNATrapGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorTrapGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSDxConfigGroup"))
)
if mibBuilder.loadTexts:
    clCSMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clCSMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement this MIB.")

clCSMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 1, 2)
)
clCSMIBComplianceRev1.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAGlobalConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXServerConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNATrapGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorTrapGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSDxConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunInfoGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunNotifsGroup"))
)
if mibBuilder.loadTexts:
    clCSMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clCSMIBComplianceRev1.setDescription("The compliance statement for the SNMP entities that implement this MIB.")

clCSMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 1, 3)
)
clCSMIBComplianceRev2.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAGlobalConfigGroupRev1"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXServerConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNATrapGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorTrapGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSDxConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunInfoGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunNotifsGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookConfigGroup"))
)
if mibBuilder.loadTexts:
    clCSMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clCSMIBComplianceRev2.setDescription("The compliance statement for the SNMP entities that implement this MIB.")

clCSMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 838, 2, 1, 4)
)
clCSMIBComplianceRev3.setObjects(
      *(("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAServerConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNAGlobalConfigGroupRev2"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXServerConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSCMXConfigGroupRev1"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNATrapGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSNASensorTrapGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSDxConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunConfigGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunInfoGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSSecTunNotifsGroup"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSWebhookConfigGroupRev1"),
        ("CISCO-LWAPP-CLOUD-SERVICES-MIB", "clCSTelemetryConfigGroup"))
)
if mibBuilder.loadTexts:
    clCSMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clCSMIBComplianceRev3.setDescription("The compliance statement for the SNMP entities that implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-CLOUD-SERVICES-MIB",
    **{"ciscoLwappCloudServicesMIB": ciscoLwappCloudServicesMIB,
       "clCSMIBNotifs": clCSMIBNotifs,
       "clCSNANotifs": clCSNANotifs,
       "clCSNASensorNotReachableDevStatus": clCSNASensorNotReachableDevStatus,
       "clCSSecTunNotifs": clCSSecTunNotifs,
       "clCSSecTunStateChange": clCSSecTunStateChange,
       "clCSMIBObjects": clCSMIBObjects,
       "clCSNAObjects": clCSNAObjects,
       "clCSNAServerConfig": clCSNAServerConfig,
       "clCSNAServerUrl": clCSNAServerUrl,
       "clCSNAServerIdToken": clCSNAServerIdToken,
       "clCSNAServerOnchangeEnable": clCSNAServerOnchangeEnable,
       "clCSNAServerSyncInterval": clCSNAServerSyncInterval,
       "clCSNAServerSubscriptionAction": clCSNAServerSubscriptionAction,
       "clCSNAServerSubscriptionTopic": clCSNAServerSubscriptionTopic,
       "cLCSNAServerResetSubscriptions": cLCSNAServerResetSubscriptions,
       "clCSNAGlobalConfig": clCSNAGlobalConfig,
       "clCSNAEnable": clCSNAEnable,
       "clCSNASensorBackhaulSSID": clCSNASensorBackhaulSSID,
       "clCSNASensorBackhaulAuthType": clCSNASensorBackhaulAuthType,
       "clCSNASensorBackhaulEapType": clCSNASensorBackhaulEapType,
       "clCSNASensorBackhaulUsername": clCSNASensorBackhaulUsername,
       "clCSNASensorBackhaulPassword": clCSNASensorBackhaulPassword,
       "clCSNASensorBackhaulPskMode": clCSNASensorBackhaulPskMode,
       "clCSNASensorBackhaulPsk": clCSNASensorBackhaulPsk,
       "clCSNAASIEnable": clCSNAASIEnable,
       "clCSNADiffSyncEnable": clCSNADiffSyncEnable,
       "clCSNATrapMgmtObjects": clCSNATrapMgmtObjects,
       "clCSNASensorLradMacAddr": clCSNASensorLradMacAddr,
       "clCSNASensorStatus": clCSNASensorStatus,
       "clCSNASensorErrCode": clCSNASensorErrCode,
       "clCSNAServerConfigTable": clCSNAServerConfigTable,
       "cLCSNAServerChannelTable": cLCSNAServerChannelTable,
       "cLCSNAServerChannelEntry": cLCSNAServerChannelEntry,
       "clCSNAServerChannelName": clCSNAServerChannelName,
       "clCSNAServerChannelSyncInterval": clCSNAServerChannelSyncInterval,
       "clCSNAServerChannelOnChangeMode": clCSNAServerChannelOnChangeMode,
       "clCSNAServerIsFilterChannel": clCSNAServerIsFilterChannel,
       "clCSNAServerChannelRowStatus": clCSNAServerChannelRowStatus,
       "clCSDXObjects": clCSDXObjects,
       "clCSDxConfig": clCSDxConfig,
       "clCSDxMode": clCSDxMode,
       "clCSCMXObjects": clCSCMXObjects,
       "clCSCMXServerConfig": clCSCMXServerConfig,
       "clCSCMXServerUrl": clCSCMXServerUrl,
       "clCSCMXServerIdToken": clCSCMXServerIdToken,
       "clCSCMXConfig": clCSCMXConfig,
       "clCSCMXEnable": clCSCMXEnable,
       "clCSCMXOnPremisesEnable": clCSCMXOnPremisesEnable,
       "clCSSecTunObjects": clCSSecTunObjects,
       "clCSSecTunConfig": clCSSecTunConfig,
       "clCSSecTunEnable": clCSSecTunEnable,
       "clCSSecTunTlsGwFqdn": clCSSecTunTlsGwFqdn,
       "clCSSecTunTlsGwIpAddrType": clCSSecTunTlsGwIpAddrType,
       "clCSSecTunTlsGwIpAddr": clCSSecTunTlsGwIpAddr,
       "clCSSecTunTlsGwPort": clCSSecTunTlsGwPort,
       "clCSSecTunPskId": clCSSecTunPskId,
       "clCSSecTunPskKey": clCSSecTunPskKey,
       "clCSSecTunRadiusEnable": clCSSecTunRadiusEnable,
       "clCSSecTunSnmpTrapEnable": clCSSecTunSnmpTrapEnable,
       "cLCSSecTunStaticNetworkTable": cLCSSecTunStaticNetworkTable,
       "cLCSSecTunStaticNetworkEntry": cLCSSecTunStaticNetworkEntry,
       "cLSCSecTunNetworkIPAddressType": cLSCSecTunNetworkIPAddressType,
       "cLSCSecTunNetworkIPAddress": cLSCSecTunNetworkIPAddress,
       "cLSCSecTunNetworkIPNetmaskType": cLSCSecTunNetworkIPNetmaskType,
       "cLSCSecTunNetworkIPNetmask": cLSCSecTunNetworkIPNetmask,
       "cLSCSecTunNetworkRowStatus": cLSCSecTunNetworkRowStatus,
       "clCSSecTunInfo": clCSSecTunInfo,
       "clCSSecTunCurrentState": clCSSecTunCurrentState,
       "clCSSecTunTlsGwIpAddrInUseType": clCSSecTunTlsGwIpAddrInUseType,
       "clCSSecTunTlsGwIpInUseAddr": clCSSecTunTlsGwIpInUseAddr,
       "clCSSecTunInnerIpAddrType": clCSSecTunInnerIpAddrType,
       "clCSSecTunInnerIpAddr": clCSSecTunInnerIpAddr,
       "clCSSecTunTLSClientProcState": clCSSecTunTLSClientProcState,
       "cLCSSecTunRouteTable": cLCSSecTunRouteTable,
       "cLCSSecTunRouteEntry": cLCSSecTunRouteEntry,
       "cLSCSecTunRouteIPAddressType": cLSCSecTunRouteIPAddressType,
       "cLSCSecTunRouteIPAddress": cLSCSecTunRouteIPAddress,
       "cLSCSecTunRouteNetmaskType": cLSCSecTunRouteNetmaskType,
       "cLSCSecTunRouteNetmask": cLSCSecTunRouteNetmask,
       "cLSCSecTunRouteTableRowStatus": cLSCSecTunRouteTableRowStatus,
       "clCSWebhookGlobalObjects": clCSWebhookGlobalObjects,
       "clCSWebhookUrl": clCSWebhookUrl,
       "clCSWebhookAuthToken": clCSWebhookAuthToken,
       "clCSWebhookEnable": clCSWebhookEnable,
       "clCSWebhookOnchangeEnable": clCSWebhookOnchangeEnable,
       "clCSWebhookSyncInterval": clCSWebhookSyncInterval,
       "clCSWebhookSubscriptionAction": clCSWebhookSubscriptionAction,
       "clCSWebhookSubscriptionTopic": clCSWebhookSubscriptionTopic,
       "cLCSWebhookResetSubscriptions": cLCSWebhookResetSubscriptions,
       "clCSWebhookTableObjects": clCSWebhookTableObjects,
       "cLCSWebhookChannelTable": cLCSWebhookChannelTable,
       "cLCSWebhookChannelEntry": cLCSWebhookChannelEntry,
       "clCSWebhookChannelName": clCSWebhookChannelName,
       "clCSWebhookChannelSyncInterval": clCSWebhookChannelSyncInterval,
       "clCSWebhookChannelOnChangeMode": clCSWebhookChannelOnChangeMode,
       "clCSWebhookChannelRowStatus": clCSWebhookChannelRowStatus,
       "clCSFilterChanTableObjects": clCSFilterChanTableObjects,
       "cLCSTelemetryFCTable": cLCSTelemetryFCTable,
       "cLCSTelemetryFCEntry": cLCSTelemetryFCEntry,
       "clCSTelemetryFCName": clCSTelemetryFCName,
       "clCSTelemetryFCParent": clCSTelemetryFCParent,
       "clCSTelemetryFCSubStatus": clCSTelemetryFCSubStatus,
       "clCSTelemetryFCFilterCount": clCSTelemetryFCFilterCount,
       "clCSTelemetryFCRowStatus": clCSTelemetryFCRowStatus,
       "cLCSTelemetryFCFilterTable": cLCSTelemetryFCFilterTable,
       "cLCSTelemetryFCFilterEntry": cLCSTelemetryFCFilterEntry,
       "clCSTelemetryFCFilter": clCSTelemetryFCFilter,
       "clCSTelemetryFCFilterRowStatus": clCSTelemetryFCFilterRowStatus,
       "clCSMIBConform": clCSMIBConform,
       "clCSMIBCompliances": clCSMIBCompliances,
       "clCSMIBCompliance": clCSMIBCompliance,
       "clCSMIBComplianceRev1": clCSMIBComplianceRev1,
       "clCSMIBComplianceRev2": clCSMIBComplianceRev2,
       "clCSMIBComplianceRev3": clCSMIBComplianceRev3,
       "clCSMIBGroups": clCSMIBGroups,
       "clCSNAServerConfigGroup": clCSNAServerConfigGroup,
       "clCSNAGlobalConfigGroup": clCSNAGlobalConfigGroup,
       "clCSCMXServerConfigGroup": clCSCMXServerConfigGroup,
       "clCSCMXConfigGroup": clCSCMXConfigGroup,
       "clCSDxConfigGroup": clCSDxConfigGroup,
       "clCSNATrapGroup": clCSNATrapGroup,
       "clCSNASensorTrapGroup": clCSNASensorTrapGroup,
       "clCSSecTunConfigGroup": clCSSecTunConfigGroup,
       "clCSSecTunInfoGroup": clCSSecTunInfoGroup,
       "clCSSecTunNotifsGroup": clCSSecTunNotifsGroup,
       "clCSNAGlobalConfigGroupRev1": clCSNAGlobalConfigGroupRev1,
       "clCSNAGlobalConfigGroupRev2": clCSNAGlobalConfigGroupRev2,
       "clCSWebhookConfigGroup": clCSWebhookConfigGroup,
       "clCSWebhookConfigGroupRev1": clCSWebhookConfigGroupRev1,
       "clCSCMXConfigGroupRev1": clCSCMXConfigGroupRev1,
       "clCSTelemetryConfigGroup": clCSTelemetryConfigGroup}
)
