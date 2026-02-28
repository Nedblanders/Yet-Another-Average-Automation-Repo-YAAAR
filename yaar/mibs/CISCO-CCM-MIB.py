# SNMP MIB module (CISCO-CCM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CCM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:07 2026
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
 InetAddressIPv4,
 InetAddressIPv6,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressIPv4",
    "InetAddressIPv6",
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

(DateAndTime,
 DisplayString,
 MacAddress,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCcmMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156)
)
if mibBuilder.loadTexts:
    ciscoCcmMIB.setRevisions(
        ("2010-07-07 00:00",
         "2009-12-03 00:00",
         "2008-08-21 00:00",
         "2008-02-12 00:00",
         "2005-09-14 00:00",
         "2005-05-09 00:00",
         "2004-08-02 00:00",
         "2003-08-25 00:00",
         "2003-05-08 00:00",
         "2002-01-11 00:00",
         "2000-12-01 00:00",
         "2000-03-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCcmMIB.setLastUpdated("201007070000Z")
if mibBuilder.loadTexts:
    ciscoCcmMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCcmMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-selsius@cisco.com")
if mibBuilder.loadTexts:
    ciscoCcmMIB.setDescription("The MIB Module for the management of a Cisco Unified Communications Manager (CUCM) application running with a Cisco Communication Network (CCN) System. CUCM is an IP-PBX which controls the call processing of a Voice Over IP (VoIP) network. A CCN system comprises multiple regions, with each region consisting of several CUCM groups with multiple CUCMs. The MIB can be used by the CUCM Application to present Provision and statistics information. Terminology: CUCM: Cisco Unified Communications Manager SCCP: Skinny Client Control Protocol SIP: Session Initiation Protocol TLS: Transport Layer Security MGCP: Media Gateway Control Protocol EM: Extension Mobility EMCC: Extension Mobility Cross Cluster")


# Types definitions


# TEXTUAL-CONVENTIONS



class CcmIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used as the Index into a table. A positive value is used to identify a unique entry in the table."


class CcmIndexOrZero(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the CcmIndex convention. The latter defines a greater than zero to identify an entry of the CUCM MIB table in the managed system. This extension permits the additional value of zero. The value zero is object- specific and must be defined as part of the description of any object which uses this syntax."


class CcmDevFailCauseCode(TextualConvention, Integer32):
    status = "deprecated"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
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
              14)
        )
    )
    namedValues = NamedValues(
        *(("noError", 0),
          ("unknown", 1),
          ("noEntryInDatabase", 2),
          ("databaseConfigurationError", 3),
          ("deviceNameUnresolveable", 4),
          ("maxDevRegReached", 5),
          ("connectivityError", 6),
          ("initializationError", 7),
          ("deviceInitiatedReset", 8),
          ("callManagerReset", 9),
          ("authenticationError", 10),
          ("invalidX509NameInCertificate", 11),
          ("invalidTLSCipher", 12),
          ("directoryNumberMismatch", 13),
          ("malformedRegisterMsg", 14))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used as means of identifying the reasons for a device communication error. noError: No Error unknown: Unknown error cause noEntryInDatabase: Device not configured properly in the CUCM database databaseConfigurationError: Device configuration error in the CUCM database deviceNameUnresolveable: The CallManager is unable to resolve the device name to an IP Address internally maxDevRegReached: Maximum number of device registrations have been reached connectivityError: CallManager is unable to establish communication with the device during registration initializationError: Indicates an error occurred when the CallManager tries to initialize the device deviceInitiatedReset: Indicates that the error was due to device initiated reset callManagerReset: Indicates that the error was due to call manager reset. authenticationError: Indicates mismatch between configured authentication mode and the authentication mode that the device is using to connect to the CallManager. invalidX509NameInCertificate: Indicates mismatch between the peer X.509 certificate subject name and what is configured for the device. invalidTLSCipher: Indicates Cipher mismatch during TLS handshake process. directoryNumberMismatch: Indicates mismatch between the directory number that the SIP device is trying to register with and the directory number configured in the CallManager for the SIP device. malformedRegisterMsg: Indicates that SIP device attempted to register with CallManager, but the REGISTER message contained formatting errors."


class CcmDevRegFailCauseCode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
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
              23,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33)
        )
    )
    namedValues = NamedValues(
        *(("noError", 0),
          ("unknown", 1),
          ("noEntryInDatabase", 2),
          ("databaseConfigurationError", 3),
          ("deviceNameUnresolveable", 4),
          ("maxDevRegExceeded", 5),
          ("connectivityError", 6),
          ("initializationError", 7),
          ("deviceInitiatedReset", 8),
          ("callManagerReset", 9),
          ("authenticationError", 10),
          ("invalidX509NameInCertificate", 11),
          ("invalidTLSCipher", 12),
          ("directoryNumberMismatch", 13),
          ("malformedRegisterMsg", 14),
          ("protocolMismatch", 15),
          ("deviceNotActive", 16),
          ("authenticatedDeviceAlreadyExists", 17),
          ("obsoleteProtocolVersion", 18),
          ("databaseTimeout", 23),
          ("registrationSequenceError", 25),
          ("invalidCapabilities", 26),
          ("capabilityResponseTimeout", 27),
          ("securityMismatch", 28),
          ("autoRegisterDBError", 29),
          ("dbAccessError", 30),
          ("autoRegisterDBConfigTimeout", 31),
          ("deviceTypeMismatch", 32),
          ("addressingModeMismatch", 33))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used as means of identifying the reasons for a device registration failure. The scope of this enumeration can expand to comply with RFC 2578. noError: No Error unknown: Unknown error cause noEntryInDatabase: Device not configured properly in the CUCM database databaseConfigurationError: Device configuration error in the CUCM database deviceNameUnresolveable: The CallManager is unable to resolve the device name to an IP Address internally maxDevRegExceeded: Maximum number of device registrations have been reached connectivityError: CallManager is unable to establish communication with the device during registration initializationError: Indicates an error occurred when the CallManager tries to initialize the device deviceInitiatedReset: Indicates that the error was due to device initiated reset callManagerReset: Indicates that the error was due to call manager reset. authenticationError: Indicates mismatch between configured authentication mode and the authentication mode that the device is using to connect to the CallManager. invalidX509NameInCertificate: Indicates mismatch between the peer X.509 certificate subject name and what is configured for the device. invalidTLSCipher: Indicates Cipher mismatch during TLS handshake process. directoryNumberMismatch: Indicates mismatch between the directory number that the SIP device is trying to register with and the directory number configured in the CallManager for the SIP device. malformedRegisterMsg: Indicates that SIP device attempted to register with CallManager, but the REGISTER message contained formatting errors. protocolMismatch: The protocol of the device (SIP or SCCP) does not match the configured protocol in CUCM. deviceNotActive: The device has not been activated. authenticatedDeviceAlreadyExists: A device with the same name is already registered with CUCM. obsoleteProtocolVersion: The SCCP device registered with an obsolete protocol version. databaseTimeout: CUCM requested device configuration data from the database but did not receive a response within 10 minutes. registrationSequenceError: A device requested configuration information from the CUCM at an unexpected time. The CUCM had not yet obtained the requested information. The device will automatically attempt to register again. If this alarm occurs again, manually reset the device. If this alarm continues to occur after the manual reset, there may be an internal firmware error. This is applicable for SCCP protocol only. invalidCapabilities: The CUCM detected an error in the media capabilities reported in the StationCapabilitiesRes message by the device during registration. The device will automatically attempt to register again. If this alarm occurs again, manually reset the device. If this alarm continues to occur after the manual reset, there may be a protocol error. This is applicable for SCCP protocol only. capabilityResponseTimeout: The CUCM timed out while waiting for the device to respond to a request to report its media capabilities. Possible causes include device power outage, network power outage, network configuration error, network delay, packet drops, and packet corruption. It is also possible to get this error if the CUCM node is experiencing high CPU usage. Verify that the device is powered up and operating. Verify that network connectivity exists between the device and CUCM, and verify that the CPU utilization is in the safe range. This is applicable for SCCP protocol only. securityMismatch: The CUCM detected a mismatch in the security settings of the device and/or the CUCM. The mismatches that can be detected are: 1) The device established a secure connection, yet reported that it does not have the ability to do authenticated signaling. 2) The device did not establish a secure connection, but the security mode configured for the device indicates that it should have done so. 3) The device established a secure connection, but the security mode configured for the device indicates that it should not have done so autoRegisterDBError: Auto-registration of a device failed for one of the following reasons: 1)Auto-registration is not allowed for the device type. 2)An error occurred while adding the auto-registering device to the database (stored procedure). dbAccessError: Device registration failed because of an error that occurred while building the station registration profile. This usually indicates a synchronization problem with the database. autoRegisterDBConfigTimeout: The CUCM timed out during auto-registration of a device. The registration profile of the device did not get inserted into the database in time. The device will automatically attempt to register again. This is applicable for SCCP protocol only. deviceTypeMismatch: The device type reported by the device does not match the device type configured on the CUCM addressingModeMismatch: The CUCM detected an error related to the addressing mode configured for the device. One of the following errors were detected: 1)The device is configured to use only IPv4 addressing, but did not specify an IPv4 address. 2)The device is configured to use only IPv6 addressing, but did not specify an IPv6 address. This is applicable for SCCP protocol only."


class CcmDevUnregCauseCode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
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
              25,
              26,
              28,
              29)
        )
    )
    namedValues = NamedValues(
        *(("noError", 0),
          ("unknown", 1),
          ("noEntryInDatabase", 2),
          ("databaseConfigurationError", 3),
          ("deviceNameUnresolveable", 4),
          ("maxDevRegExceeded", 5),
          ("connectivityError", 6),
          ("initializationError", 7),
          ("deviceInitiatedReset", 8),
          ("callManagerReset", 9),
          ("deviceUnregistered", 10),
          ("malformedRegisterMsg", 11),
          ("sccpDeviceThrottling", 12),
          ("keepAliveTimeout", 13),
          ("configurationMismatch", 14),
          ("callManagerRestart", 15),
          ("duplicateRegistration", 16),
          ("callManagerApplyConfig", 17),
          ("deviceNoResponse", 18),
          ("emLoginLogout", 19),
          ("emccLoginLogout", 20),
          ("energywisePowerSavePlus", 21),
          ("callManagerForcedRestart", 22),
          ("sourceIPAddrChanged", 23),
          ("sourcePortChanged", 24),
          ("registrationSequenceError", 25),
          ("invalidCapabilities", 26),
          ("fallbackInitiated", 28),
          ("deviceSwitch", 29))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used as means of identifying the reasons for a device getting unregistered. The scope of this enumeration can expand to comply with RFC 2578. noError: No Error unknown: Unknown error cause noEntryInDatabase: Device not configured properly in the CUCM database databaseConfigurationError: Device configuration error in the CUCM database deviceNameUnresolveable: The CallManager is unable to resolve the device name to an IP Address internally maxDevRegExceeded: Maximum number of device registrations have been reached connectivityError: CallManager is unable to establish communication with the device during registration initializationError: Indicates an error occurred when the CallManager tries to initialize the device deviceInitiatedReset: Indicates that the error was due to device initiated reset callManagerReset: Indicates that the error was due to call manager reset. deviceUnregistered: DeviceUnregistered. malformedRegisterMsg: Indicates that SIP device attempted to register with CallManager, but the REGISTER message contained formatting errors. sccpDeviceThrottling: The indicated SCCP device exceeded the maximum number of events allowed per-SCCP device. keepAliveTimeout: A KeepAlive message was not received. Possible causes include device power outage, network power outage, network configuration error, network delay,packet drops, packet corruption and CUCM node experiencing high CPU usage. configurationMismatch: The configuration on the SIP device does not match the configuration in CUCM. callManagerRestart: A device restart was initiated from CUCM Administration, either due to an explicit command from an administrator or due to a configuration change such as adding, deleting or changing a directory number associated with the device. duplicateRegistration: CUCM detected that the device attempted to register to two nodes at the same time. CUCM initiated a restart to the phone to force it to re-home to a single node. callManagerApplyConfig: CUCM configuration is changed. deviceNoResponse: Device is not responding Service Control Notify from CUCM. emLoginLogout: The device has been unregistered due to an Extension Mobility login or logout. emccLoginLogout: The device has been unregistered due to an Extension Mobility Cross Cluster login or logout. powerSavePlus: The device powered off as a result of the Power Save Plus feature that is enabled for this device. When the device powers off, it remains unregistered from CUCM until the Phone On Time defined in the Product Specific Configuration for this device. callManagerForcedRestart: The device did not respond to an Apply Config request and as a result, CUCM had sent a restart request to the device. The device may be offline due to a power outage or network problem. Confirm that the device is powered-up and that network connectivity exists between the device and CUCM. This is applicable for SIP protocol only. sourceIPAddrChanged: The device has been unregistered because the IP address in the Contact header of the REGISTER message has changed. The device will be automatically re-registered. No action is necessary. This is applicable for SIP protocol only. sourcePortChanged: The device has been unregistered because the port number in the Contact header of the REGISTER message has changed. The device will be automatically re-registered. No action is necessary. This is applicable for SIP protocol only. registrationSequenceError: A device requested configuration information from the CUCM at an unexpected time. The CUCM no longer had the requested information in memory. invalidCapabilities: The CUCM detected an error in the updated media capabilities reported by the device. The device reported the capabilities in one of the StationUpdateCapabilities message variants. This is applicable for SCCP protocol only. fallbackInitiated The device has initiated a fallback and will automatically re-register to a higher-priority CUCM. No action is necessary. deviceSwitch A second instance of an endpoint with the same device name has registered and assumed control. No action is necessary."


class CcmDeviceStatus(TextualConvention, Integer32):
    status = "current"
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
        *(("unknown", 1),
          ("registered", 2),
          ("unregistered", 3),
          ("rejected", 4),
          ("partiallyregistered", 5))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used to identify the registration status of a device with the local call manager. unknown: The registration status of the device is unknown registered: The device has successfully registered with the local call manager unregistered: The device is no longer registered with the local call manager rejected: Registration request from the device was rejected by the local call manager. partiallyregistered: At least one but not all of the lines are successfully registered to the local call manager. Applicable only to SIP phones."


class CcmPhoneProtocolType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("sccp", 2),
          ("sip", 3))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used to identify the protocol between phone and Cisco Call Manager. unknown: The phone protocol is unknown sccp: The phone protocol is SCCP sip: The phone protocol is SIP."


class CcmDeviceLineStatus(TextualConvention, Integer32):
    status = "current"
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
        *(("unknown", 1),
          ("registered", 2),
          ("unregistered", 3),
          ("rejected", 4))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used to identify the registration status of a line of the device with the local call manager. unknown: The registration status of the device line is unknown registered: The device line has successfully registered with the local call manager unregistered: The device line is no longer registered with the local call manager rejected: Registration request from the device line was rejected by the local call manager."


class CcmSIPTransportProtocolType(TextualConvention, Integer32):
    status = "current"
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
        *(("unknown", 1),
          ("tcp", 2),
          ("udp", 3),
          ("tcpAndUdp", 4),
          ("tls", 5))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the possible transport protocol types which are used for setting up SIP calls unknown: The SIP Trunk transport type is unknown tcp: The SIP Trunk transport type is tcp udp: The SIP Trunk transport type is udp tcpAndUdp: The SIP Trunk transport type is tcp and udp. Applicable only for InTransportProtocolType. tls: The SIP Trunk transport type is tls."


class CcmDeviceProductId(TextualConvention, Integer32):
    status = "obsolete"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(-2,
              -1,
              1,
              2,
              3,
              4,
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
              27,
              43,
              44,
              45,
              46,
              47,
              49,
              52,
              55,
              58,
              59,
              62,
              65,
              66,
              67,
              68,
              69,
              70,
              71,
              72,
              75,
              76,
              77,
              80,
              81,
              90,
              95,
              10001,
              20000,
              20002,
              30004,
              30005,
              30006,
              30007,
              30011,
              30019,
              30020)
        )
    )
    namedValues = NamedValues(
        *(("other", -2),
          ("unknown", -1),
          ("gwyCiscoCat6KT1", 1),
          ("gwyCiscoCat6KE1", 2),
          ("gwyCiscoCat6KFXS", 3),
          ("gwyCiscoCat6KFXO", 4),
          ("gwyCiscoDT24Plus", 7),
          ("gwyCiscoDT30Plus", 8),
          ("gwyCiscoDT24", 9),
          ("gwyCiscoAT2", 10),
          ("gwyCiscoAT4", 11),
          ("gwyCiscoAT8", 12),
          ("gwyCiscoAS2", 13),
          ("gwyCiscoAS4", 14),
          ("gwyCiscoAS8", 15),
          ("h323Phone", 16),
          ("h323Trunk", 17),
          ("gwyCiscoMGCPFXOPort", 18),
          ("gwyCiscoMGCPFXSPort", 19),
          ("voiceMailUOnePort", 27),
          ("gwyCiscoVG200", 43),
          ("gwyCisco26XX", 44),
          ("gwyCisco362X", 45),
          ("gwyCisco364X", 46),
          ("gwyCisco366X", 47),
          ("h323AnonymousGatewy", 49),
          ("gwyCiscoMGCPT1Port", 52),
          ("gwyCiscoMGCPE1Port", 55),
          ("gwyCiscoCat4224VoiceGwySwitch", 58),
          ("gwyCiscoCat4000AccessGwyModule", 59),
          ("gwyCiscoIAD2400", 62),
          ("gwyCiscoVGCEndPoint", 65),
          ("gwyCiscoVG224AndV248", 66),
          ("gwyCiscoSlotVGCPort", 67),
          ("gwyCiscoVGCBox", 68),
          ("gwyCiscoATA186", 69),
          ("gwyCiscoICS77XXMRP2XX", 70),
          ("gwyCiscoICS77XXASI81", 71),
          ("gwyCiscoICS77XXASI160", 72),
          ("h323H225GKControlledTrunk", 75),
          ("h323ICTGKControlled", 76),
          ("h323ICTNonGKControlled", 77),
          ("gwyCiscoCat6000AVVIDServModule", 80),
          ("gwyCiscoWSX6600", 81),
          ("gwyCiscoMGCPBRIPort", 90),
          ("sipTrunk", 95),
          ("gwyCiscoWSSVCCMMMS", 10001),
          ("gwyCisco3745", 20000),
          ("gwyCisco3725", 20002),
          ("gwyCiscoICS77XXMRP3XX", 30004),
          ("gwyCiscoICS77XXMRP38FXS", 30005),
          ("gwyCiscoICS77XXMRP316FXS", 30006),
          ("gwyCiscoICS77XXMRP38FXOM1", 30007),
          ("gwyCisco269X", 30011),
          ("gwyCisco1760", 30019),
          ("gwyCisco1751", 30020))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used to identify the product id of a device. gwyCiscoCat6KT1(1): Cisco Catalyst 6000 T1 VoIP Gateway gwyCiscoCat6KE1(2): Cisco Catalyst 6000 E1 VoIP Gateway gwyCiscoCat6KFXS(3): Cisco Catalyst 6000 24 Port FXS Gateway gwyCiscoCat6KFXO(4): Cisco Catalyst 6000 12 Port FXO Gateway gwyCiscoDT24Plus(7): Cisco DT-24+ Gateway gwyCiscoDT30Plus(8): Cisco DT-30+ Gateway gwyCiscoDT24(9): Cisco DT-24 Gateway gwyCiscoAT2(10): Cisco AT2 Gateway gwyCiscoAT4(11): Cisco AT4 Gateway gwyCiscoAT8(12): Cisco AT8 Gateway gwyCiscoAS2(13): Cisco AS2 Gateway gwyCiscoAS4(14): Cisco AS4 Gateway gwyCiscoAS8(15): Cisco AS8 Gateway gwyCiscoMGCPFXOPort(18): Cisco MGCP FXO Port gwyCiscoMGCPFXSPort(19): Cisco MGCP FXS Port gwyCiscoVG200(43): Cisco VG200 gwyCisco26XX(44): Cisco 26XX gwyCisco362X(45): Cisco 362X gwyCisco364X(46): Cisco 364X gwyCisco366X(47): Cisco 366X gwyCiscoMGCPT1Port(52): Cisco MGCP T1 Port gwyCiscoMGCPE1Port(55): Cisco MGCP E1 Port gwyCiscoCat4224VoiceGwySwitch(58): Cisco CAT 4224 Voice Gateway Switch gwyCiscoCat4000AccessGwyModule(59): Cisco CAT 4000 Access Gateway Module gwyCiscoIAD2400(62): Cisco IAD2400 gwyCiscoVGCEndPoint(65): Cisco VGC PHONE gwyCiscoVG224AndV248(66): Cisco VGC Gateway gwyCiscoSlotVGCPort(67): Cisco VGC Port gwyciscoVGCBox(68): Cisco VGC Box gwyCiscoATA186(69): Cisco ATA 186 gwyCiscoICS77XXMRP2XX(70): Cisco ICS77XX-MRP2XX gwyCiscoICS77XXASI81(71): Cisco ICS77XX-ASI81 gwyCiscoICS77XXASI160(72): Cisco ICS77XX-ASI160 gwyCiscoCat6000AVVIDServModule(80): Cisco Catalyst 6000 AVVID Services Module gwyCiscoWSX6600(81): Cisco WS-X6600 gwyCiscoMGCPBRIPort(90): Cisco MGCP BRI Port gwyCiscoWSSVCCMMMS(10001): Cisco WS-SVC-CMM-MS gwyCisco3745(20000): Cisco 3745 gwyCisco3725(20002): Cisco 3725 gwyCiscoICS77XXMRP3XX(30004): Cisco ICS77XX MRP3XX gwyCiscoICS77XXMRP38FXS(30005): Cisco ICS77XX MRP3 8FXS gwyCiscoICS77XXMRP316FXS(30006): Cisco ICS77XX MRP3 16FXS gwyCiscoICS77XXMRP38FXOM1(30007): Cisco ICS77XX MRP3 8FXO M1 gwyCisco269X(30011): Cisco 269X gwyCisco1760(30019): Cisco 1760 gwyCisco1751(30020): Cisco 1751 h323Phone(16): H323 Phone h323Trunk(17): H323 Trunk h323AnonymousGateway(49): H323 Anonymous Gateway h323H225GKControlledTrunk(75): H225 Trunk Gatekeeper Controlled h323ICTGKControlled(76): Inter-Cluster Trunk Gatekeeper Controlled h323ICTNonGKControlled(77): Inter-Cluster Trunk Non-Gatekeeper Controlled voiceMailUOnePort(27): Uone Port sipTrunk(95): SIP Trunk unknown(-1): Unknown Device Product Id other(-2): Unidentified Device Product Id."


# MIB Managed Objects in the order of their OIDs

_CiscoCcmMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCcmMIBObjects = _CiscoCcmMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1)
)
_CcmGeneralInfo_ObjectIdentity = ObjectIdentity
ccmGeneralInfo = _CcmGeneralInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1)
)
_CcmGroupTable_Object = MibTable
ccmGroupTable = _CcmGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ccmGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmGroupTable.setDescription("The table containing the CallManager groups in a call manager cluster.")
_CcmGroupEntry_Object = MibTableRow
ccmGroupEntry = _CcmGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 1, 1)
)
ccmGroupEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmGroupIndex"),
)
if mibBuilder.loadTexts:
    ccmGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmGroupEntry.setDescription("An entry (conceptual row) in the CallManager Group table, containing the information about a CallManager group in a call manager cluster. An entry is created to represent a CallManager Group. New entries to the CallManager Group table in the database are created when the User inserts a new CallManager Group via the CallManager Web Admin pages. This entry is subsequently picked up by the CUCM SNMP Agent.")
_CcmGroupIndex_Type = CcmIndex
_CcmGroupIndex_Object = MibTableColumn
ccmGroupIndex = _CcmGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 1, 1, 1),
    _CcmGroupIndex_Type()
)
ccmGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmGroupIndex.setDescription("An arbitrary integer, selected by the local CUCM which uniquely identifies a CallManager Group.")


class _CcmGroupName_Type(SnmpAdminString):
    """Custom type ccmGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmGroupName_Type.__name__ = "SnmpAdminString"
_CcmGroupName_Object = MibTableColumn
ccmGroupName = _CcmGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 1, 1, 2),
    _CcmGroupName_Type()
)
ccmGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGroupName.setStatus("current")
if mibBuilder.loadTexts:
    ccmGroupName.setDescription("The name of the CallManager Group.")
_CcmGroupTftpDefault_Type = TruthValue
_CcmGroupTftpDefault_Object = MibTableColumn
ccmGroupTftpDefault = _CcmGroupTftpDefault_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 1, 1, 3),
    _CcmGroupTftpDefault_Type()
)
ccmGroupTftpDefault.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGroupTftpDefault.setStatus("current")
if mibBuilder.loadTexts:
    ccmGroupTftpDefault.setDescription("Whether this is the default TFTP server group or not.")
_CcmTable_Object = MibTable
ccmTable = _CcmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ccmTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmTable.setDescription("The table containing information of all the CUCMs in a CUCM cluster that the local CUCM knows about. When the local CUCM is restarted, this table will be refreshed.")
_CcmEntry_Object = MibTableRow
ccmEntry = _CcmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1)
)
ccmEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmIndex"),
)
if mibBuilder.loadTexts:
    ccmEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmEntry.setDescription("An entry (conceptual row) in the CallManager table, containing the information about a CallManager.")
_CcmIndex_Type = CcmIndex
_CcmIndex_Object = MibTableColumn
ccmIndex = _CcmIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1, 1),
    _CcmIndex_Type()
)
ccmIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmIndex.setDescription("An arbitrary integer, selected by the local CUCM, which uniquely identifies a CallManager in a call manager cluster.")


class _CcmName_Type(SnmpAdminString):
    """Custom type ccmName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmName_Type.__name__ = "SnmpAdminString"
_CcmName_Object = MibTableColumn
ccmName = _CcmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1, 2),
    _CcmName_Type()
)
ccmName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmName.setStatus("current")
if mibBuilder.loadTexts:
    ccmName.setDescription("The host name of the CallManager.")


class _CcmDescription_Type(SnmpAdminString):
    """Custom type ccmDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcmDescription_Type.__name__ = "SnmpAdminString"
_CcmDescription_Object = MibTableColumn
ccmDescription = _CcmDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1, 3),
    _CcmDescription_Type()
)
ccmDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccmDescription.setDescription("The description for the CallManager.")


class _CcmVersion_Type(SnmpAdminString):
    """Custom type ccmVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 24),
    )


_CcmVersion_Type.__name__ = "SnmpAdminString"
_CcmVersion_Object = MibTableColumn
ccmVersion = _CcmVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1, 4),
    _CcmVersion_Type()
)
ccmVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVersion.setStatus("current")
if mibBuilder.loadTexts:
    ccmVersion.setDescription("The version number of the CallManager software.")


class _CcmStatus_Type(Integer32):
    """Custom type ccmStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("up", 2),
          ("down", 3))
    )


_CcmStatus_Type.__name__ = "Integer32"
_CcmStatus_Object = MibTableColumn
ccmStatus = _CcmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1, 5),
    _CcmStatus_Type()
)
ccmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmStatus.setDescription("The current status of the CallManager. A CallManager is up if the SNMP Agent received a system up event from the local CUCM unknown: Current status of the CallManager is Unknown up: CallManager is running & is able to communicate with other CallManagers down: CallManager is down or the Agent is unable to communicate with the local CallManager.")
_CcmInetAddressType_Type = InetAddressType
_CcmInetAddressType_Object = MibTableColumn
ccmInetAddressType = _CcmInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1, 6),
    _CcmInetAddressType_Type()
)
ccmInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmInetAddressType.setDescription("This object identifies IP address type of the Cisco Call Manager defined in ccmInetAddress.")
_CcmInetAddress_Type = InetAddress
_CcmInetAddress_Object = MibTableColumn
ccmInetAddress = _CcmInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1, 7),
    _CcmInetAddress_Type()
)
ccmInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmInetAddress.setDescription("This object identifies IP address of the Cisco Call Manager. The type of address for this is identified by ccmInetAddressType.")


class _CcmClusterId_Type(SnmpAdminString):
    """Custom type ccmClusterId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmClusterId_Type.__name__ = "SnmpAdminString"
_CcmClusterId_Object = MibTableColumn
ccmClusterId = _CcmClusterId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1, 8),
    _CcmClusterId_Type()
)
ccmClusterId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmClusterId.setStatus("current")
if mibBuilder.loadTexts:
    ccmClusterId.setDescription("The unique ID of the Cluster to which this CallManager belongs. At any point in time, the Cluster Id helps in associating a CallManager to any given Cluster.")
_CcmInetAddress2Type_Type = InetAddressType
_CcmInetAddress2Type_Object = MibTableColumn
ccmInetAddress2Type = _CcmInetAddress2Type_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1, 9),
    _CcmInetAddress2Type_Type()
)
ccmInetAddress2Type.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmInetAddress2Type.setStatus("current")
if mibBuilder.loadTexts:
    ccmInetAddress2Type.setDescription("This object identifies IP address type of the Cisco Unified Communications Manager defined in ccmInetAddress2.")
_CcmInetAddress2_Type = InetAddress
_CcmInetAddress2_Object = MibTableColumn
ccmInetAddress2 = _CcmInetAddress2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 2, 1, 10),
    _CcmInetAddress2_Type()
)
ccmInetAddress2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmInetAddress2.setStatus("current")
if mibBuilder.loadTexts:
    ccmInetAddress2.setDescription("This object identifies the additional IP(v4/v6) address details of Cisco Unified Communications Manager. The type of address for this object is identified by ccmInetAddress2Type.")
_CcmGroupMappingTable_Object = MibTable
ccmGroupMappingTable = _CcmGroupMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ccmGroupMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmGroupMappingTable.setDescription("The table containing the list of all CallManager to group mappings in a call manager cluster. When the local call manager is down, this table will be empty.")
_CcmGroupMappingEntry_Object = MibTableRow
ccmGroupMappingEntry = _CcmGroupMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 3, 1)
)
ccmGroupMappingEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmGroupIndex"),
    (0, "CISCO-CCM-MIB", "ccmIndex"),
)
if mibBuilder.loadTexts:
    ccmGroupMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmGroupMappingEntry.setDescription("An entry (conceptual row) in the CallManager group Mapping table, containing the information about a mapping between a CallManager and a CallManager group.")
_CcmCMGroupMappingCMPriority_Type = Unsigned32
_CcmCMGroupMappingCMPriority_Object = MibTableColumn
ccmCMGroupMappingCMPriority = _CcmCMGroupMappingCMPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 3, 1, 1),
    _CcmCMGroupMappingCMPriority_Type()
)
ccmCMGroupMappingCMPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCMGroupMappingCMPriority.setStatus("current")
if mibBuilder.loadTexts:
    ccmCMGroupMappingCMPriority.setDescription("The priority of the CallManager in the group. Sets the order of the CallManager in the list.")
_CcmRegionTable_Object = MibTable
ccmRegionTable = _CcmRegionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 4)
)
if mibBuilder.loadTexts:
    ccmRegionTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegionTable.setDescription("The table containing the list of all geographically separated regions in a CCN system.")
_CcmRegionEntry_Object = MibTableRow
ccmRegionEntry = _CcmRegionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 4, 1)
)
ccmRegionEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmRegionIndex"),
)
if mibBuilder.loadTexts:
    ccmRegionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegionEntry.setDescription("An entry (conceptual row) in the Region Table, containing the information about a region.")
_CcmRegionIndex_Type = CcmIndex
_CcmRegionIndex_Object = MibTableColumn
ccmRegionIndex = _CcmRegionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 4, 1, 1),
    _CcmRegionIndex_Type()
)
ccmRegionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmRegionIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegionIndex.setDescription("An arbitrary integer, selected by the local CUCM, which uniquely identifies a Region Name in the table.")


class _CcmRegionName_Type(SnmpAdminString):
    """Custom type ccmRegionName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmRegionName_Type.__name__ = "SnmpAdminString"
_CcmRegionName_Object = MibTableColumn
ccmRegionName = _CcmRegionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 4, 1, 2),
    _CcmRegionName_Type()
)
ccmRegionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRegionName.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegionName.setDescription("The name of the CallManager region.")
_CcmRegionPairTable_Object = MibTable
ccmRegionPairTable = _CcmRegionPairTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ccmRegionPairTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegionPairTable.setDescription("The table containing the list of all geographical region pairs defined for a call manager cluster. The pair consists of the Source region and Destination region.")
_CcmRegionPairEntry_Object = MibTableRow
ccmRegionPairEntry = _CcmRegionPairEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 5, 1)
)
ccmRegionPairEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmRegionSrcIndex"),
    (0, "CISCO-CCM-MIB", "ccmRegionDestIndex"),
)
if mibBuilder.loadTexts:
    ccmRegionPairEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegionPairEntry.setDescription("An entry (conceptual row) in the Region Pair Table, containing the information about bandwidth restrictions when communicating between the two specified regions.")
_CcmRegionSrcIndex_Type = CcmIndex
_CcmRegionSrcIndex_Object = MibTableColumn
ccmRegionSrcIndex = _CcmRegionSrcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 5, 1, 1),
    _CcmRegionSrcIndex_Type()
)
ccmRegionSrcIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmRegionSrcIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegionSrcIndex.setDescription("The index of the Source Region in the Region table.")
_CcmRegionDestIndex_Type = CcmIndex
_CcmRegionDestIndex_Object = MibTableColumn
ccmRegionDestIndex = _CcmRegionDestIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 5, 1, 2),
    _CcmRegionDestIndex_Type()
)
ccmRegionDestIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmRegionDestIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegionDestIndex.setDescription("The index of the Destination Region in the Region table.")


class _CcmRegionAvailableBandWidth_Type(Integer32):
    """Custom type ccmRegionAvailableBandWidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("bwG723", 3),
          ("bwG729", 4),
          ("bwG711", 5),
          ("bwGSM", 6),
          ("bwWideband", 7))
    )


_CcmRegionAvailableBandWidth_Type.__name__ = "Integer32"
_CcmRegionAvailableBandWidth_Object = MibTableColumn
ccmRegionAvailableBandWidth = _CcmRegionAvailableBandWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 5, 1, 3),
    _CcmRegionAvailableBandWidth_Type()
)
ccmRegionAvailableBandWidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRegionAvailableBandWidth.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegionAvailableBandWidth.setDescription("The maximum available bandwidth between the two given regions. unknown: Unknown Bandwidth other: Unidentified Bandwidth bwG723: For low bandwidth using G.723 codec bwG729: For low bandwidth using G.729 codec bwG711: For high bandwidth using G.711 codec bwGSM: For GSM bandwidth 13K bwWideband: For Wideband 256K.")
_CcmTimeZoneTable_Object = MibTable
ccmTimeZoneTable = _CcmTimeZoneTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 6)
)
if mibBuilder.loadTexts:
    ccmTimeZoneTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmTimeZoneTable.setDescription("The table containing the list of all time zone groups in a call manager cluster.")
_CcmTimeZoneEntry_Object = MibTableRow
ccmTimeZoneEntry = _CcmTimeZoneEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 6, 1)
)
ccmTimeZoneEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmTimeZoneIndex"),
)
if mibBuilder.loadTexts:
    ccmTimeZoneEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmTimeZoneEntry.setDescription("An entry (conceptual row) in the time zone Table, containing the information about a particular time zone group.")
_CcmTimeZoneIndex_Type = CcmIndex
_CcmTimeZoneIndex_Object = MibTableColumn
ccmTimeZoneIndex = _CcmTimeZoneIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 6, 1, 1),
    _CcmTimeZoneIndex_Type()
)
ccmTimeZoneIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmTimeZoneIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmTimeZoneIndex.setDescription("An arbitrary integer, selected by the local CUCM, which uniquely identifies a Time Zone group entry in the table.")


class _CcmTimeZoneName_Type(SnmpAdminString):
    """Custom type ccmTimeZoneName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmTimeZoneName_Type.__name__ = "SnmpAdminString"
_CcmTimeZoneName_Object = MibTableColumn
ccmTimeZoneName = _CcmTimeZoneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 6, 1, 2),
    _CcmTimeZoneName_Type()
)
ccmTimeZoneName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmTimeZoneName.setStatus("current")
if mibBuilder.loadTexts:
    ccmTimeZoneName.setDescription("The name of the time zone group.")


class _CcmTimeZoneOffset_Type(Integer32):
    """Custom type ccmTimeZoneOffset based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-12, 12),
    )


_CcmTimeZoneOffset_Type.__name__ = "Integer32"
_CcmTimeZoneOffset_Object = MibTableColumn
ccmTimeZoneOffset = _CcmTimeZoneOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 6, 1, 3),
    _CcmTimeZoneOffset_Type()
)
ccmTimeZoneOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmTimeZoneOffset.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmTimeZoneOffset.setDescription("The offset of the time zone group's time zone from GMT.")


class _CcmTimeZoneOffsetHours_Type(Integer32):
    """Custom type ccmTimeZoneOffsetHours based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-12, 12),
    )


_CcmTimeZoneOffsetHours_Type.__name__ = "Integer32"
_CcmTimeZoneOffsetHours_Object = MibTableColumn
ccmTimeZoneOffsetHours = _CcmTimeZoneOffsetHours_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 6, 1, 4),
    _CcmTimeZoneOffsetHours_Type()
)
ccmTimeZoneOffsetHours.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmTimeZoneOffsetHours.setStatus("current")
if mibBuilder.loadTexts:
    ccmTimeZoneOffsetHours.setDescription("The offset hours of the time zone group's time zone from GMT.")


class _CcmTimeZoneOffsetMinutes_Type(Integer32):
    """Custom type ccmTimeZoneOffsetMinutes based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-59, 59),
    )


_CcmTimeZoneOffsetMinutes_Type.__name__ = "Integer32"
_CcmTimeZoneOffsetMinutes_Object = MibTableColumn
ccmTimeZoneOffsetMinutes = _CcmTimeZoneOffsetMinutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 6, 1, 5),
    _CcmTimeZoneOffsetMinutes_Type()
)
ccmTimeZoneOffsetMinutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmTimeZoneOffsetMinutes.setStatus("current")
if mibBuilder.loadTexts:
    ccmTimeZoneOffsetMinutes.setDescription("The offset minutes of the time zone group's time zone from GMT.")
_CcmDevicePoolTable_Object = MibTable
ccmDevicePoolTable = _CcmDevicePoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 7)
)
if mibBuilder.loadTexts:
    ccmDevicePoolTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmDevicePoolTable.setDescription("The table containing the list of all device pools in a call manager cluster. A Device Pool contains Region, Date/Time Group and CallManager Group criteria that will be common among many devices.")
_CcmDevicePoolEntry_Object = MibTableRow
ccmDevicePoolEntry = _CcmDevicePoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 7, 1)
)
ccmDevicePoolEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmDevicePoolIndex"),
)
if mibBuilder.loadTexts:
    ccmDevicePoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmDevicePoolEntry.setDescription("An entry (conceptual row) in the device pool Table, containing the information about a particular device pool.")
_CcmDevicePoolIndex_Type = CcmIndex
_CcmDevicePoolIndex_Object = MibTableColumn
ccmDevicePoolIndex = _CcmDevicePoolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 7, 1, 1),
    _CcmDevicePoolIndex_Type()
)
ccmDevicePoolIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmDevicePoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmDevicePoolIndex.setDescription("An arbitrary integer, selected by the local CUCM, which uniquely identifies a Device Pool entry in the table. Each entry contains Region, Date/Time Group and CallManager Group criteria that will be common among many devices, for that entry.")


class _CcmDevicePoolName_Type(SnmpAdminString):
    """Custom type ccmDevicePoolName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmDevicePoolName_Type.__name__ = "SnmpAdminString"
_CcmDevicePoolName_Object = MibTableColumn
ccmDevicePoolName = _CcmDevicePoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 7, 1, 2),
    _CcmDevicePoolName_Type()
)
ccmDevicePoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmDevicePoolName.setStatus("current")
if mibBuilder.loadTexts:
    ccmDevicePoolName.setDescription("The name of the device pool.")
_CcmDevicePoolRegionIndex_Type = CcmIndexOrZero
_CcmDevicePoolRegionIndex_Object = MibTableColumn
ccmDevicePoolRegionIndex = _CcmDevicePoolRegionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 7, 1, 3),
    _CcmDevicePoolRegionIndex_Type()
)
ccmDevicePoolRegionIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmDevicePoolRegionIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmDevicePoolRegionIndex.setDescription("A positive value of this index is used to identify the Region to which this Device Pool entry belongs. A value of 0 indicates that the index to the Region table is Unknown.")
_CcmDevicePoolTimeZoneIndex_Type = CcmIndexOrZero
_CcmDevicePoolTimeZoneIndex_Object = MibTableColumn
ccmDevicePoolTimeZoneIndex = _CcmDevicePoolTimeZoneIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 7, 1, 4),
    _CcmDevicePoolTimeZoneIndex_Type()
)
ccmDevicePoolTimeZoneIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmDevicePoolTimeZoneIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmDevicePoolTimeZoneIndex.setDescription("A positive value of this index is used to identify the TimeZone to which this Device Pool entry belongs. A value of 0 indicates that the index to the TimeZone table is Unknown.")
_CcmDevicePoolGroupIndex_Type = CcmIndexOrZero
_CcmDevicePoolGroupIndex_Object = MibTableColumn
ccmDevicePoolGroupIndex = _CcmDevicePoolGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 7, 1, 5),
    _CcmDevicePoolGroupIndex_Type()
)
ccmDevicePoolGroupIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmDevicePoolGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmDevicePoolGroupIndex.setDescription("A positive value of this index is used to identify the CallManager Group to which this Device Pool entry belongs. A value of 0 indicates that the index to the CallManager Group table is Unknown.")
_CcmProductTypeTable_Object = MibTable
ccmProductTypeTable = _CcmProductTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 8)
)
if mibBuilder.loadTexts:
    ccmProductTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmProductTypeTable.setDescription("The table containing the list of product types supported in a call manager cluster. The product types will include the list of phone types, gateway types, media device types, H323 device types, CTI device types, Voice Messaging device types and SIP device types.")
_CcmProductTypeEntry_Object = MibTableRow
ccmProductTypeEntry = _CcmProductTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 8, 1)
)
ccmProductTypeEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmProductTypeIndex"),
)
if mibBuilder.loadTexts:
    ccmProductTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmProductTypeEntry.setDescription("An entry (conceptual row) in the ccmProductTypeTable, containing the information about a product type supported in a call manager cluster. An entry is created to represent a product type.")
_CcmProductTypeIndex_Type = CcmIndex
_CcmProductTypeIndex_Object = MibTableColumn
ccmProductTypeIndex = _CcmProductTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 8, 1, 1),
    _CcmProductTypeIndex_Type()
)
ccmProductTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmProductTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmProductTypeIndex.setDescription("An arbitrary integer, selected by the local CUCM, which uniquely identifies an entry in the ccmProductTypeTable.")
_CcmProductType_Type = Unsigned32
_CcmProductType_Object = MibTableColumn
ccmProductType = _CcmProductType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 8, 1, 2),
    _CcmProductType_Type()
)
ccmProductType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmProductType.setStatus("current")
if mibBuilder.loadTexts:
    ccmProductType.setDescription("The type of the product as defined in the CUCM database.")


class _CcmProductName_Type(SnmpAdminString):
    """Custom type ccmProductName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 100),
    )


_CcmProductName_Type.__name__ = "SnmpAdminString"
_CcmProductName_Object = MibTableColumn
ccmProductName = _CcmProductName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 8, 1, 3),
    _CcmProductName_Type()
)
ccmProductName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmProductName.setStatus("current")
if mibBuilder.loadTexts:
    ccmProductName.setDescription("The name of the product as defined in the CUCM database.")


class _CcmProductCategory_Type(Integer32):
    """Custom type ccmProductCategory based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(-1,
              0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("unknown", -1),
          ("notApplicable", 0),
          ("phone", 1),
          ("gateway", 2),
          ("h323Device", 3),
          ("ctiDevice", 4),
          ("voiceMailDevice", 5),
          ("mediaResourceDevice", 6),
          ("huntListDevice", 7),
          ("sipDevice", 8))
    )


_CcmProductCategory_Type.__name__ = "Integer32"
_CcmProductCategory_Object = MibTableColumn
ccmProductCategory = _CcmProductCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 1, 8, 1, 4),
    _CcmProductCategory_Type()
)
ccmProductCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmProductCategory.setStatus("current")
if mibBuilder.loadTexts:
    ccmProductCategory.setDescription("The category of the product. unknown: Unknown product category notApplicable: Not Applicable phone: Phone gateway: Gateway h323Device: H323 Device ctiDevice: CTI Device voiceMailDevice: Voice Messaging Device mediaResourceDevice: Media Resource Device huntListDevice: Hunt List Device sipDevice: SIP Device.")
_CcmPhoneInfo_ObjectIdentity = ObjectIdentity
ccmPhoneInfo = _CcmPhoneInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2)
)
_CcmPhoneTable_Object = MibTable
ccmPhoneTable = _CcmPhoneTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ccmPhoneTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneTable.setDescription("The table containing the list of all IP Phone devices which have tried to register with the local CUCM at least once. When the local CUCM is restarted, this table will be refreshed.")
_CcmPhoneEntry_Object = MibTableRow
ccmPhoneEntry = _CcmPhoneEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1)
)
ccmPhoneEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmPhoneIndex"),
)
if mibBuilder.loadTexts:
    ccmPhoneEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneEntry.setDescription("An entry (conceptual row) in the phone Table, containing information about a particular phone device.")
_CcmPhoneIndex_Type = CcmIndex
_CcmPhoneIndex_Object = MibTableColumn
ccmPhoneIndex = _CcmPhoneIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 1),
    _CcmPhoneIndex_Type()
)
ccmPhoneIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmPhoneIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneIndex.setDescription("An arbitrary integer, selected by the local CUCM, which uniquely identifies a Phone within the CallManager.")
_CcmPhonePhysicalAddress_Type = MacAddress
_CcmPhonePhysicalAddress_Object = MibTableColumn
ccmPhonePhysicalAddress = _CcmPhonePhysicalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 2),
    _CcmPhonePhysicalAddress_Type()
)
ccmPhonePhysicalAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhonePhysicalAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhonePhysicalAddress.setDescription("The physical address(MAC address) of the IP phone.")


class _CcmPhoneType_Type(Integer32):
    """Custom type ccmPhoneType based on Integer32"""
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
              16)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("cisco30SPplus", 3),
          ("cisco12SPplus", 4),
          ("cisco12SP", 5),
          ("cisco12S", 6),
          ("cisco30VIP", 7),
          ("ciscoTeleCasterBid", 8),
          ("ciscoTeleCasterMgr", 9),
          ("ciscoTeleCasterBusiness", 10),
          ("ciscoSoftPhone", 11),
          ("ciscoConferencePhone", 12),
          ("cisco7902", 13),
          ("cisco7905", 14),
          ("cisco7912", 15),
          ("cisco7970", 16))
    )


_CcmPhoneType_Type.__name__ = "Integer32"
_CcmPhoneType_Object = MibTableColumn
ccmPhoneType = _CcmPhoneType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 3),
    _CcmPhoneType_Type()
)
ccmPhoneType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneType.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneType.setDescription("The type of the phone device. unknown: Unknown phone type other: Unidentified phone type cisco30SPplus: IP Phone 30 SP+ cisco12SPplus: IP Phone 12 SP+ cisco12SP: IP Phone 12 SP cisco12S: IP Phone 12 S cisco30VIP: IP Phone 30 VIP ciscoTeleCasterBid: IP Phone Telecaster 7910 ciscoTeleCasterMgr: IP Phone Telecaster 7960 ciscoTeleCasterBusiness: IP Phone Telecaster 7940 ciscoSoftPhone: Softphone ciscoConferencePhone: IP Conference Station 7935 cisco7902: IP Phone 7902 cisco7905: IP Phone 7905 cisco7912: IP Phone 7912 cisco7970: IP Phone 7970.")


class _CcmPhoneDescription_Type(SnmpAdminString):
    """Custom type ccmPhoneDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcmPhoneDescription_Type.__name__ = "SnmpAdminString"
_CcmPhoneDescription_Object = MibTableColumn
ccmPhoneDescription = _CcmPhoneDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 4),
    _CcmPhoneDescription_Type()
)
ccmPhoneDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneDescription.setDescription("The description about the phone itself.")


class _CcmPhoneUserName_Type(SnmpAdminString):
    """Custom type ccmPhoneUserName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcmPhoneUserName_Type.__name__ = "SnmpAdminString"
_CcmPhoneUserName_Object = MibTableColumn
ccmPhoneUserName = _CcmPhoneUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 5),
    _CcmPhoneUserName_Type()
)
ccmPhoneUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneUserName.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneUserName.setDescription("The name of the user of the phone. When the phone is not in use, the name would refer to the last known user of the phone.")
_CcmPhoneIpAddress_Type = IpAddress
_CcmPhoneIpAddress_Object = MibTableColumn
ccmPhoneIpAddress = _CcmPhoneIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 6),
    _CcmPhoneIpAddress_Type()
)
ccmPhoneIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneIpAddress.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneIpAddress.setDescription("The last known IP address of the phone.")
_CcmPhoneStatus_Type = CcmDeviceStatus
_CcmPhoneStatus_Object = MibTableColumn
ccmPhoneStatus = _CcmPhoneStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 7),
    _CcmPhoneStatus_Type()
)
ccmPhoneStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatus.setDescription("The status of the phone. The status of the Phone changes from Unknown to registered when it registers itself with the local CUCM.")
_CcmPhoneTimeLastRegistered_Type = DateAndTime
_CcmPhoneTimeLastRegistered_Object = MibTableColumn
ccmPhoneTimeLastRegistered = _CcmPhoneTimeLastRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 8),
    _CcmPhoneTimeLastRegistered_Type()
)
ccmPhoneTimeLastRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneTimeLastRegistered.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneTimeLastRegistered.setDescription("The time when the phone last registered with the CallManager.")


class _CcmPhoneE911Location_Type(SnmpAdminString):
    """Custom type ccmPhoneE911Location based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcmPhoneE911Location_Type.__name__ = "SnmpAdminString"
_CcmPhoneE911Location_Object = MibTableColumn
ccmPhoneE911Location = _CcmPhoneE911Location_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 9),
    _CcmPhoneE911Location_Type()
)
ccmPhoneE911Location.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneE911Location.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneE911Location.setDescription("The E911 location of the phone.")


class _CcmPhoneLoadID_Type(SnmpAdminString):
    """Custom type ccmPhoneLoadID based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmPhoneLoadID_Type.__name__ = "SnmpAdminString"
_CcmPhoneLoadID_Object = MibTableColumn
ccmPhoneLoadID = _CcmPhoneLoadID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 10),
    _CcmPhoneLoadID_Type()
)
ccmPhoneLoadID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneLoadID.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneLoadID.setDescription("This object identifies the configured load ID for the phone device.")


class _CcmPhoneLastError_Type(Integer32):
    """Custom type ccmPhoneLastError based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_CcmPhoneLastError_Type.__name__ = "Integer32"
_CcmPhoneLastError_Object = MibTableColumn
ccmPhoneLastError = _CcmPhoneLastError_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 11),
    _CcmPhoneLastError_Type()
)
ccmPhoneLastError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneLastError.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneLastError.setDescription("A positive value or 0 indicates the last error reported by the phone. A value of -1 indicates that the last error reported is Unknown.")
_CcmPhoneTimeLastError_Type = DateAndTime
_CcmPhoneTimeLastError_Object = MibTableColumn
ccmPhoneTimeLastError = _CcmPhoneTimeLastError_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 12),
    _CcmPhoneTimeLastError_Type()
)
ccmPhoneTimeLastError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneTimeLastError.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneTimeLastError.setDescription("The amount of time elapsed since the last phone error occurred. The reference point for this time is the time the last error occurred, as reported by the local CUCM.")
_CcmPhoneDevicePoolIndex_Type = CcmIndexOrZero
_CcmPhoneDevicePoolIndex_Object = MibTableColumn
ccmPhoneDevicePoolIndex = _CcmPhoneDevicePoolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 13),
    _CcmPhoneDevicePoolIndex_Type()
)
ccmPhoneDevicePoolIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneDevicePoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneDevicePoolIndex.setDescription("A positive value of this index is used to identify the Device Pool to which this Phone entry belongs. A value of 0 indicates that the index to the Device Pool table is Unknown.")
_CcmPhoneInetAddressType_Type = InetAddressType
_CcmPhoneInetAddressType_Object = MibTableColumn
ccmPhoneInetAddressType = _CcmPhoneInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 14),
    _CcmPhoneInetAddressType_Type()
)
ccmPhoneInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneInetAddressType.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmPhoneInetAddressType.setDescription("This object identifies the IP address type of the phone.")
_CcmPhoneInetAddress_Type = InetAddress
_CcmPhoneInetAddress_Object = MibTableColumn
ccmPhoneInetAddress = _CcmPhoneInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 15),
    _CcmPhoneInetAddress_Type()
)
ccmPhoneInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneInetAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmPhoneInetAddress.setDescription("This object identifies the last known IP address of the phone. The type of address for this is identified by ccmPhoneInetAddressType.")
_CcmPhoneStatusReason_Type = CcmDevFailCauseCode
_CcmPhoneStatusReason_Object = MibTableColumn
ccmPhoneStatusReason = _CcmPhoneStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 16),
    _CcmPhoneStatusReason_Type()
)
ccmPhoneStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneStatusReason.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmPhoneStatusReason.setDescription("The reason code associated with the phone status change.")
_CcmPhoneTimeLastStatusUpdt_Type = DateAndTime
_CcmPhoneTimeLastStatusUpdt_Object = MibTableColumn
ccmPhoneTimeLastStatusUpdt = _CcmPhoneTimeLastStatusUpdt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 17),
    _CcmPhoneTimeLastStatusUpdt_Type()
)
ccmPhoneTimeLastStatusUpdt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneTimeLastStatusUpdt.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneTimeLastStatusUpdt.setDescription("The time the status of the phone changed.")
_CcmPhoneProductTypeIndex_Type = CcmIndexOrZero
_CcmPhoneProductTypeIndex_Object = MibTableColumn
ccmPhoneProductTypeIndex = _CcmPhoneProductTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 18),
    _CcmPhoneProductTypeIndex_Type()
)
ccmPhoneProductTypeIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneProductTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneProductTypeIndex.setDescription("A positive value of this index is used to identify the related product type entry in the ccmProductTypeTable. A value of 0 indicates that the index to the ccmProductTypeTable is Unknown.")
_CcmPhoneProtocol_Type = CcmPhoneProtocolType
_CcmPhoneProtocol_Object = MibTableColumn
ccmPhoneProtocol = _CcmPhoneProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 19),
    _CcmPhoneProtocol_Type()
)
ccmPhoneProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneProtocol.setDescription("The protocol used between the phone and Cisco Call Manager.")


class _CcmPhoneName_Type(SnmpAdminString):
    """Custom type ccmPhoneName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmPhoneName_Type.__name__ = "SnmpAdminString"
_CcmPhoneName_Object = MibTableColumn
ccmPhoneName = _CcmPhoneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 20),
    _CcmPhoneName_Type()
)
ccmPhoneName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneName.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneName.setDescription("The name of the phone. The name of the phone can be <prefix> + MAC Address, where <prefix> is SEP for Cisco SCCP and SIP Phones. In the case of other phones such as communicator (soft phone) it can be free-form name, a string which uniquely identifies the phone.")
_CcmPhoneInetAddressIPv4_Type = InetAddressIPv4
_CcmPhoneInetAddressIPv4_Object = MibTableColumn
ccmPhoneInetAddressIPv4 = _CcmPhoneInetAddressIPv4_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 21),
    _CcmPhoneInetAddressIPv4_Type()
)
ccmPhoneInetAddressIPv4.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneInetAddressIPv4.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneInetAddressIPv4.setDescription("This object identifies the last known primary IPv4 address of the Phone Device. This object contains value zero if IPV4 address is not available.")
_CcmPhoneInetAddressIPv6_Type = InetAddressIPv6
_CcmPhoneInetAddressIPv6_Object = MibTableColumn
ccmPhoneInetAddressIPv6 = _CcmPhoneInetAddressIPv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 22),
    _CcmPhoneInetAddressIPv6_Type()
)
ccmPhoneInetAddressIPv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneInetAddressIPv6.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneInetAddressIPv6.setDescription("This object identifies the last known primary IPv6 address of the Phone device. This object contains value zero if IPV6 address is not available")


class _CcmPhoneIPv4Attribute_Type(Integer32):
    """Custom type ccmPhoneIPv4Attribute based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("adminOnly", 1),
          ("controlOnly", 2),
          ("adminAndControl", 3))
    )


_CcmPhoneIPv4Attribute_Type.__name__ = "Integer32"
_CcmPhoneIPv4Attribute_Object = MibTableColumn
ccmPhoneIPv4Attribute = _CcmPhoneIPv4Attribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 23),
    _CcmPhoneIPv4Attribute_Type()
)
ccmPhoneIPv4Attribute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneIPv4Attribute.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneIPv4Attribute.setDescription("This object identifies the scope of ccmPhoneInetAddressIPv4. unknown(0): It is not known if ccmPhoneInetAddressIPv4 is used for Administration purpose or Controlling purpose. adminOnly(1): ccmPhoneInetAddressIPv4 is used for the serviceability/administrative purpose. controlOnly(2): ccmPhoneInetAddressIPv4 is used for signaling/registration purpose. adminAndControl(3): ccmPhoneInetAddressIPv4 is used for controlling as well as administrative purpose.")


class _CcmPhoneIPv6Attribute_Type(Integer32):
    """Custom type ccmPhoneIPv6Attribute based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("adminOnly", 1),
          ("controlOnly", 2),
          ("adminAndControl", 3))
    )


_CcmPhoneIPv6Attribute_Type.__name__ = "Integer32"
_CcmPhoneIPv6Attribute_Object = MibTableColumn
ccmPhoneIPv6Attribute = _CcmPhoneIPv6Attribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 24),
    _CcmPhoneIPv6Attribute_Type()
)
ccmPhoneIPv6Attribute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneIPv6Attribute.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneIPv6Attribute.setDescription("This object identifies the scope of ccmPhoneInetAddressIPv6. unknown(0): It is not known if ccmPhoneInetAddressIPv6 is used for Administration purpose or Controlling purpose. adminOnly(1): ccmPhoneInetAddressIPv6 is used for the serviceability/administrative purpose. controlOnly(2): ccmPhoneInetAddressIPv6 is used for signaling/registration purpose. adminAndControl(3):ccmPhoneInetAddressIPv6 is used for controlling as well as administrative purpose.")
_CcmPhoneActiveLoadID_Type = SnmpAdminString
_CcmPhoneActiveLoadID_Object = MibTableColumn
ccmPhoneActiveLoadID = _CcmPhoneActiveLoadID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 25),
    _CcmPhoneActiveLoadID_Type()
)
ccmPhoneActiveLoadID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneActiveLoadID.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneActiveLoadID.setDescription("This object identifies the ID of actual load that is successfully loaded and running on the phone device. If the phone is successfully upgraded to the new load then ccmPhoneLoadID and ccmPhoneActiveLoadID will have same value. If the upgrade fails then the ccmPhoneLoadID has the configured load ID and ccmPhoneActiveLoadID has the actual load ID that is running on the phone.")
_CcmPhoneUnregReason_Type = CcmDevUnregCauseCode
_CcmPhoneUnregReason_Object = MibTableColumn
ccmPhoneUnregReason = _CcmPhoneUnregReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 26),
    _CcmPhoneUnregReason_Type()
)
ccmPhoneUnregReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneUnregReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneUnregReason.setDescription("The reason code associated with unregistered phone.")
_CcmPhoneRegFailReason_Type = CcmDevRegFailCauseCode
_CcmPhoneRegFailReason_Object = MibTableColumn
ccmPhoneRegFailReason = _CcmPhoneRegFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 1, 1, 27),
    _CcmPhoneRegFailReason_Type()
)
ccmPhoneRegFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneRegFailReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneRegFailReason.setDescription("The reason code associated with registration failed phone.")
_CcmPhoneExtensionTable_Object = MibTable
ccmPhoneExtensionTable = _CcmPhoneExtensionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ccmPhoneExtensionTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneExtensionTable.setDescription("The table containing the list of all phone extensions associated with the registered and unregistered phones in the ccmPhoneTable.")
_CcmPhoneExtensionEntry_Object = MibTableRow
ccmPhoneExtensionEntry = _CcmPhoneExtensionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 2, 1)
)
ccmPhoneExtensionEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmPhoneExtensionIndex"),
)
if mibBuilder.loadTexts:
    ccmPhoneExtensionEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneExtensionEntry.setDescription("An entry (conceptual row) in the phone extension Table, containing the information about a particular phone extension.")
_CcmPhoneExtensionIndex_Type = CcmIndex
_CcmPhoneExtensionIndex_Object = MibTableColumn
ccmPhoneExtensionIndex = _CcmPhoneExtensionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 2, 1, 1),
    _CcmPhoneExtensionIndex_Type()
)
ccmPhoneExtensionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmPhoneExtensionIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneExtensionIndex.setDescription("An arbitrary integer, selected by the local CUCM, which uniquely identifies a Phone Extension within the CallManager.")


class _CcmPhoneExtension_Type(SnmpAdminString):
    """Custom type ccmPhoneExtension based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 24),
    )


_CcmPhoneExtension_Type.__name__ = "SnmpAdminString"
_CcmPhoneExtension_Object = MibTableColumn
ccmPhoneExtension = _CcmPhoneExtension_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 2, 1, 2),
    _CcmPhoneExtension_Type()
)
ccmPhoneExtension.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtension.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneExtension.setDescription("The extension number of the extension.")
_CcmPhoneExtensionIpAddress_Type = IpAddress
_CcmPhoneExtensionIpAddress_Object = MibTableColumn
ccmPhoneExtensionIpAddress = _CcmPhoneExtensionIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 2, 1, 3),
    _CcmPhoneExtensionIpAddress_Type()
)
ccmPhoneExtensionIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtensionIpAddress.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneExtensionIpAddress.setDescription("The IP address of the extension.")
_CcmPhoneExtensionMultiLines_Type = Unsigned32
_CcmPhoneExtensionMultiLines_Object = MibTableColumn
ccmPhoneExtensionMultiLines = _CcmPhoneExtensionMultiLines_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 2, 1, 4),
    _CcmPhoneExtensionMultiLines_Type()
)
ccmPhoneExtensionMultiLines.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtensionMultiLines.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneExtensionMultiLines.setDescription("The number of multiline appearances for each phone extension.")
_CcmPhoneExtensionInetAddressType_Type = InetAddressType
_CcmPhoneExtensionInetAddressType_Object = MibTableColumn
ccmPhoneExtensionInetAddressType = _CcmPhoneExtensionInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 2, 1, 5),
    _CcmPhoneExtensionInetAddressType_Type()
)
ccmPhoneExtensionInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtensionInetAddressType.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneExtensionInetAddressType.setDescription("Represents the type of address stored in ccmPhoneExtensionInetAddress.")
_CcmPhoneExtensionInetAddress_Type = InetAddress
_CcmPhoneExtensionInetAddress_Object = MibTableColumn
ccmPhoneExtensionInetAddress = _CcmPhoneExtensionInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 2, 1, 6),
    _CcmPhoneExtensionInetAddress_Type()
)
ccmPhoneExtensionInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtensionInetAddress.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneExtensionInetAddress.setDescription("The IP address of the extension.")
_CcmPhoneFailedTable_Object = MibTable
ccmPhoneFailedTable = _CcmPhoneFailedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3)
)
if mibBuilder.loadTexts:
    ccmPhoneFailedTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedTable.setDescription("The table containing the list of all phones which attempted to register with the local call manager and failed. The entries which have not been updated and kept at least for the duration specified in the ccmPhoneFailedStorePeriod will be deleted. Reasons for these failures could be due to configuration error, maximum number of phones has been reached, lost contact, etc.")
_CcmPhoneFailedEntry_Object = MibTableRow
ccmPhoneFailedEntry = _CcmPhoneFailedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1)
)
ccmPhoneFailedEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmPhoneFailedIndex"),
)
if mibBuilder.loadTexts:
    ccmPhoneFailedEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedEntry.setDescription("An entry (conceptual row) in the PhoneFailed Table, one for each phone failure in the CUCM.")
_CcmPhoneFailedIndex_Type = CcmIndex
_CcmPhoneFailedIndex_Object = MibTableColumn
ccmPhoneFailedIndex = _CcmPhoneFailedIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 1),
    _CcmPhoneFailedIndex_Type()
)
ccmPhoneFailedIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmPhoneFailedIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedIndex.setDescription("An arbitrary integer, selected by the local CUCM, which is incremented with each new entry in the ccmPhoneFailedTable. This integer value will wrap if needed.")
_CcmPhoneFailedTime_Type = DateAndTime
_CcmPhoneFailedTime_Object = MibTableColumn
ccmPhoneFailedTime = _CcmPhoneFailedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 2),
    _CcmPhoneFailedTime_Type()
)
ccmPhoneFailedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailedTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedTime.setDescription("The time when the phone failed to register with the CallManager.")


class _CcmPhoneFailedName_Type(SnmpAdminString):
    """Custom type ccmPhoneFailedName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CcmPhoneFailedName_Type.__name__ = "SnmpAdminString"
_CcmPhoneFailedName_Object = MibTableColumn
ccmPhoneFailedName = _CcmPhoneFailedName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 3),
    _CcmPhoneFailedName_Type()
)
ccmPhoneFailedName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailedName.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneFailedName.setDescription("The name assigned to the phone when it is added to the CallManager. It contains an ASCII form of the phone's MAC Address.")
_CcmPhoneFailedInetAddressType_Type = InetAddressType
_CcmPhoneFailedInetAddressType_Object = MibTableColumn
ccmPhoneFailedInetAddressType = _CcmPhoneFailedInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 4),
    _CcmPhoneFailedInetAddressType_Type()
)
ccmPhoneFailedInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailedInetAddressType.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmPhoneFailedInetAddressType.setDescription("This object identifies the IP address type of the phone that is experiencing communication failure. The value of this object is 'unknown(0)' if the IP address of a phone is not available.")
_CcmPhoneFailedInetAddress_Type = InetAddress
_CcmPhoneFailedInetAddress_Object = MibTableColumn
ccmPhoneFailedInetAddress = _CcmPhoneFailedInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 5),
    _CcmPhoneFailedInetAddress_Type()
)
ccmPhoneFailedInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailedInetAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmPhoneFailedInetAddress.setDescription("This object identifies the last known IP address of the phone experiencing a communication failure. If the IP address of a device is not available then this object contains an empty string. The type of address for this is identified by ccmPhoneFailedInetAddressType")
_CcmPhoneFailCauseCode_Type = CcmDevFailCauseCode
_CcmPhoneFailCauseCode_Object = MibTableColumn
ccmPhoneFailCauseCode = _CcmPhoneFailCauseCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 6),
    _CcmPhoneFailCauseCode_Type()
)
ccmPhoneFailCauseCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailCauseCode.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmPhoneFailCauseCode.setDescription("States the reason for the phone device communication error.")
_CcmPhoneFailedMacAddress_Type = MacAddress
_CcmPhoneFailedMacAddress_Object = MibTableColumn
ccmPhoneFailedMacAddress = _CcmPhoneFailedMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 7),
    _CcmPhoneFailedMacAddress_Type()
)
ccmPhoneFailedMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailedMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedMacAddress.setDescription("The MAC address of the failed phone.")
_CcmPhoneFailedInetAddressIPv4_Type = InetAddressIPv4
_CcmPhoneFailedInetAddressIPv4_Object = MibTableColumn
ccmPhoneFailedInetAddressIPv4 = _CcmPhoneFailedInetAddressIPv4_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 8),
    _CcmPhoneFailedInetAddressIPv4_Type()
)
ccmPhoneFailedInetAddressIPv4.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailedInetAddressIPv4.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedInetAddressIPv4.setDescription("This object identifies the last known primary IPv4 address of the phone experiencing a communication failure. This object contains value zero if IPV4 address is not available.")
_CcmPhoneFailedInetAddressIPv6_Type = InetAddressIPv6
_CcmPhoneFailedInetAddressIPv6_Object = MibTableColumn
ccmPhoneFailedInetAddressIPv6 = _CcmPhoneFailedInetAddressIPv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 9),
    _CcmPhoneFailedInetAddressIPv6_Type()
)
ccmPhoneFailedInetAddressIPv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailedInetAddressIPv6.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedInetAddressIPv6.setDescription("This object identifies the last known primary IPv6 address of the phone experiencing a communication failure. This object contains value zero if IPV6 address is not available.")


class _CcmPhoneFailedIPv4Attribute_Type(Integer32):
    """Custom type ccmPhoneFailedIPv4Attribute based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("adminOnly", 1),
          ("controlOnly", 2),
          ("adminAndControl", 3))
    )


_CcmPhoneFailedIPv4Attribute_Type.__name__ = "Integer32"
_CcmPhoneFailedIPv4Attribute_Object = MibTableColumn
ccmPhoneFailedIPv4Attribute = _CcmPhoneFailedIPv4Attribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 10),
    _CcmPhoneFailedIPv4Attribute_Type()
)
ccmPhoneFailedIPv4Attribute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailedIPv4Attribute.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedIPv4Attribute.setDescription("This object identifies the scope of ccmPhoneFailedInetAddressIPv4. unknown(0):It is not known if ccmPhoneFailedInetAddressIPv4 is used for Administration purpose or Controlling purpose. adminOnly(1): ccmPhoneFailedInetAddressIPv4 is used for the serviceability/administrative purpose. controlOnly(2): ccmPhoneFailedInetAddressIPv4 is used for signaling/registration purpose. adminAndControl(3): ccmPhoneFailedInetAddressIPv4 is used for controlling as well as administrative purpose.")


class _CcmPhoneFailedIPv6Attribute_Type(Integer32):
    """Custom type ccmPhoneFailedIPv6Attribute based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("adminOnly", 1),
          ("controlOnly", 2),
          ("adminAndControl", 3))
    )


_CcmPhoneFailedIPv6Attribute_Type.__name__ = "Integer32"
_CcmPhoneFailedIPv6Attribute_Object = MibTableColumn
ccmPhoneFailedIPv6Attribute = _CcmPhoneFailedIPv6Attribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 11),
    _CcmPhoneFailedIPv6Attribute_Type()
)
ccmPhoneFailedIPv6Attribute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailedIPv6Attribute.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedIPv6Attribute.setDescription("This object identifies the scope of ccmPhoneFailedInetAddressIPv6. unknown(0):It is not known if ccmPhoneFailedInetAddressIPv6 is used for Administration purpose or Controlling purpose. adminOnly(1): ccmPhoneFailedInetAddressIPv6 is used for the serviceability/administrative purpose. controlOnly(2): ccmPhoneFailedInetAddressIPv6 is used for signaling/registration purpose. adminAndControl(3): ccmPhoneFailedInetAddressIPv6 is used for controlling as well as administrative purpose.")
_CcmPhoneFailedRegFailReason_Type = CcmDevRegFailCauseCode
_CcmPhoneFailedRegFailReason_Object = MibTableColumn
ccmPhoneFailedRegFailReason = _CcmPhoneFailedRegFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 3, 1, 12),
    _CcmPhoneFailedRegFailReason_Type()
)
ccmPhoneFailedRegFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneFailedRegFailReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedRegFailReason.setDescription("The reason code associated with registration failed phone.")
_CcmPhoneStatusUpdateTable_Object = MibTable
ccmPhoneStatusUpdateTable = _CcmPhoneStatusUpdateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 4)
)
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateTable.setDescription("The table containing the list of all phone status updates with respect to the local call manager. This table will only have registered, unregistered, and partially-registered status updates. The rejected phones are stored in the ccmPhoneFailedTable. Each entry of this table is stored at least for the duration specified in the ccmPhoneStatusUpdateStorePeriod object, after that it will be deleted.")
_CcmPhoneStatusUpdateEntry_Object = MibTableRow
ccmPhoneStatusUpdateEntry = _CcmPhoneStatusUpdateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 4, 1)
)
ccmPhoneStatusUpdateEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmPhoneStatusUpdateIndex"),
)
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateEntry.setDescription("An entry (conceptual row) in the PhoneStatusUpdate Table, one for each phone status update in the CUCM.")
_CcmPhoneStatusUpdateIndex_Type = CcmIndex
_CcmPhoneStatusUpdateIndex_Object = MibTableColumn
ccmPhoneStatusUpdateIndex = _CcmPhoneStatusUpdateIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 4, 1, 1),
    _CcmPhoneStatusUpdateIndex_Type()
)
ccmPhoneStatusUpdateIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateIndex.setDescription("An arbitrary integer, selected by the local CUCM, which is incremented with each new entry in the ccmPhoneStatusUpdateTable. This integer value will wrap if needed.")
_CcmPhoneStatusPhoneIndex_Type = CcmIndexOrZero
_CcmPhoneStatusPhoneIndex_Object = MibTableColumn
ccmPhoneStatusPhoneIndex = _CcmPhoneStatusPhoneIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 4, 1, 2),
    _CcmPhoneStatusPhoneIndex_Type()
)
ccmPhoneStatusPhoneIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneStatusPhoneIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusPhoneIndex.setDescription("A positive value of this index is used to identify an entry in the ccmPhoneTable. A value of 0 indicates that the index to the ccmPhoneTable is Unknown.")
_CcmPhoneStatusUpdateTime_Type = DateAndTime
_CcmPhoneStatusUpdateTime_Object = MibTableColumn
ccmPhoneStatusUpdateTime = _CcmPhoneStatusUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 4, 1, 3),
    _CcmPhoneStatusUpdateTime_Type()
)
ccmPhoneStatusUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateTime.setDescription("The time of the phone's registration status change.")


class _CcmPhoneStatusUpdateType_Type(Integer32):
    """Custom type ccmPhoneStatusUpdateType based on Integer32"""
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
        *(("unknown", 1),
          ("phoneRegistered", 2),
          ("phoneUnregistered", 3),
          ("phonePartiallyregistered", 4))
    )


_CcmPhoneStatusUpdateType_Type.__name__ = "Integer32"
_CcmPhoneStatusUpdateType_Object = MibTableColumn
ccmPhoneStatusUpdateType = _CcmPhoneStatusUpdateType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 4, 1, 4),
    _CcmPhoneStatusUpdateType_Type()
)
ccmPhoneStatusUpdateType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateType.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateType.setDescription("States the type of phone status change. unknown: Unknown status phoneRegistered: Phone has registered with the Callmanager phoneUnregistered: Phone is no longer registered with the callmanager phonePartiallyregistered: Phone is partially registered with the callmanager.")
_CcmPhoneStatusUpdateReason_Type = CcmDevFailCauseCode
_CcmPhoneStatusUpdateReason_Object = MibTableColumn
ccmPhoneStatusUpdateReason = _CcmPhoneStatusUpdateReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 4, 1, 5),
    _CcmPhoneStatusUpdateReason_Type()
)
ccmPhoneStatusUpdateReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateReason.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateReason.setDescription("The reason code associated with the phone status change.")
_CcmPhoneStatusUnregReason_Type = CcmDevUnregCauseCode
_CcmPhoneStatusUnregReason_Object = MibTableColumn
ccmPhoneStatusUnregReason = _CcmPhoneStatusUnregReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 4, 1, 6),
    _CcmPhoneStatusUnregReason_Type()
)
ccmPhoneStatusUnregReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneStatusUnregReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusUnregReason.setDescription("The reason code associated with unregistered phone.")
_CcmPhoneStatusRegFailReason_Type = CcmDevRegFailCauseCode
_CcmPhoneStatusRegFailReason_Object = MibTableColumn
ccmPhoneStatusRegFailReason = _CcmPhoneStatusRegFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 4, 1, 7),
    _CcmPhoneStatusRegFailReason_Type()
)
ccmPhoneStatusRegFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneStatusRegFailReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusRegFailReason.setDescription("The reason code associated with registration failed phone.")
_CcmPhoneExtnTable_Object = MibTable
ccmPhoneExtnTable = _CcmPhoneExtnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 5)
)
if mibBuilder.loadTexts:
    ccmPhoneExtnTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneExtnTable.setDescription("The table containing the list of all phone extensions associated with the registered and unregistered phones in the ccmPhoneTable. This table has combination index ccmPhoneIndex, ccmPhoneExtnIndex so the ccmPhoneTable and the ccmPhoneExtnTable entries can be related.")
_CcmPhoneExtnEntry_Object = MibTableRow
ccmPhoneExtnEntry = _CcmPhoneExtnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 5, 1)
)
ccmPhoneExtnEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmPhoneIndex"),
    (0, "CISCO-CCM-MIB", "ccmPhoneExtnIndex"),
)
if mibBuilder.loadTexts:
    ccmPhoneExtnEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneExtnEntry.setDescription("An entry (conceptual row) in the phone extension Table, containing the information about a particular phone extension.")
_CcmPhoneExtnIndex_Type = CcmIndex
_CcmPhoneExtnIndex_Object = MibTableColumn
ccmPhoneExtnIndex = _CcmPhoneExtnIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 5, 1, 1),
    _CcmPhoneExtnIndex_Type()
)
ccmPhoneExtnIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmPhoneExtnIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneExtnIndex.setDescription("An arbitrary integer, selected by the local CUCM, which uniquely identifies a Phone Extension within the CallManager.")


class _CcmPhoneExtn_Type(SnmpAdminString):
    """Custom type ccmPhoneExtn based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 24),
    )


_CcmPhoneExtn_Type.__name__ = "SnmpAdminString"
_CcmPhoneExtn_Object = MibTableColumn
ccmPhoneExtn = _CcmPhoneExtn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 5, 1, 2),
    _CcmPhoneExtn_Type()
)
ccmPhoneExtn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtn.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneExtn.setDescription("The extension number of the extension.")
_CcmPhoneExtnMultiLines_Type = Unsigned32
_CcmPhoneExtnMultiLines_Object = MibTableColumn
ccmPhoneExtnMultiLines = _CcmPhoneExtnMultiLines_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 5, 1, 3),
    _CcmPhoneExtnMultiLines_Type()
)
ccmPhoneExtnMultiLines.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtnMultiLines.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneExtnMultiLines.setDescription("The number of multiline appearances for each phone extension.")
_CcmPhoneExtnInetAddressType_Type = InetAddressType
_CcmPhoneExtnInetAddressType_Object = MibTableColumn
ccmPhoneExtnInetAddressType = _CcmPhoneExtnInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 5, 1, 4),
    _CcmPhoneExtnInetAddressType_Type()
)
ccmPhoneExtnInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtnInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneExtnInetAddressType.setDescription("This object identifies the IP address type of the phone extension.")
_CcmPhoneExtnInetAddress_Type = InetAddress
_CcmPhoneExtnInetAddress_Object = MibTableColumn
ccmPhoneExtnInetAddress = _CcmPhoneExtnInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 5, 1, 5),
    _CcmPhoneExtnInetAddress_Type()
)
ccmPhoneExtnInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtnInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneExtnInetAddress.setDescription("This object identifies the IP address of the phone extension. The type of address for this is identified by ccmPhoneExtnInetAddressType.")
_CcmPhoneExtnStatus_Type = CcmDeviceLineStatus
_CcmPhoneExtnStatus_Object = MibTableColumn
ccmPhoneExtnStatus = _CcmPhoneExtnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 2, 5, 1, 6),
    _CcmPhoneExtnStatus_Type()
)
ccmPhoneExtnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtnStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneExtnStatus.setDescription("Represents the status of this phone line.")
_CcmGatewayInfo_ObjectIdentity = ObjectIdentity
ccmGatewayInfo = _CcmGatewayInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3)
)
_CcmGatewayTable_Object = MibTable
ccmGatewayTable = _CcmGatewayTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ccmGatewayTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayTable.setDescription("The table containing the list of all gateway devices which have tried to register with the local CUCM at least once. When the local CUCM is restarted, this table will be refreshed.")
_CcmGatewayEntry_Object = MibTableRow
ccmGatewayEntry = _CcmGatewayEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1)
)
ccmGatewayEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmGatewayIndex"),
)
if mibBuilder.loadTexts:
    ccmGatewayEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayEntry.setDescription("An entry (conceptual row) in the gateway Table, one for each gateway device in the CUCM.")
_CcmGatewayIndex_Type = CcmIndex
_CcmGatewayIndex_Object = MibTableColumn
ccmGatewayIndex = _CcmGatewayIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 1),
    _CcmGatewayIndex_Type()
)
ccmGatewayIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmGatewayIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayIndex.setDescription("An arbitrary integer, selected by the local CUCM, which uniquely identifies a Gateway within the scope of the local call manager.")


class _CcmGatewayName_Type(SnmpAdminString):
    """Custom type ccmGatewayName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmGatewayName_Type.__name__ = "SnmpAdminString"
_CcmGatewayName_Object = MibTableColumn
ccmGatewayName = _CcmGatewayName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 2),
    _CcmGatewayName_Type()
)
ccmGatewayName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayName.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayName.setDescription("This is the Gateway name assigned to the Gateway in the CallManager. This name is assigned when a new device of type Gateway is added to the CallManager.")


class _CcmGatewayType_Type(Integer32):
    """Custom type ccmGatewayType based on Integer32"""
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
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("ciscoAnalogAccess", 3),
          ("ciscoDigitalAccessPRI", 4),
          ("ciscoDigitalAccessT1", 5),
          ("ciscoDigitalAccessPRIPlus", 6),
          ("ciscoDigitalAccessWSX6608E1", 7),
          ("ciscoDigitalAccessWSX6608T1", 8),
          ("ciscoAnalogAccessWSX6624", 9),
          ("ciscoMGCPStation", 10),
          ("ciscoDigitalAccessE1Plus", 11),
          ("ciscoDigitalAccessT1Plus", 12),
          ("ciscoDigitalAccessWSX6608PRI", 13),
          ("ciscoAnalogAccessWSX6612", 14),
          ("ciscoMGCPTrunk", 15),
          ("ciscoVG200", 16),
          ("cisco26XX", 17),
          ("cisco362X", 18),
          ("cisco364X", 19),
          ("cisco366X", 20),
          ("ciscoCat4224VoiceGatewaySwitch", 21),
          ("ciscoCat4000AccessGatewayModule", 22),
          ("ciscoIAD2400", 23),
          ("ciscoVGCEndPoint", 24),
          ("ciscoVG224VG248Gateway", 25),
          ("ciscoVGCBox", 26),
          ("ciscoATA186", 27),
          ("ciscoICS77XXMRP2XX", 28),
          ("ciscoICS77XXASI81", 29),
          ("ciscoICS77XXASI160", 30),
          ("ciscoSlotVGCPort", 31),
          ("ciscoCat6000AVVIDServModule", 32),
          ("ciscoWSX6600", 33),
          ("ciscoWSSVCCMMMS", 34),
          ("cisco3745", 35),
          ("cisco3725", 36),
          ("ciscoICS77XXMRP3XX", 37),
          ("ciscoICS77XXMRP38FXS", 38),
          ("ciscoICS77XXMRP316FXS", 39),
          ("ciscoICS77XXMRP38FXOM1", 40),
          ("cisco269X", 41),
          ("cisco1760", 42),
          ("cisco1751", 43),
          ("ciscoMGCPBRIPort", 44))
    )


_CcmGatewayType_Type.__name__ = "Integer32"
_CcmGatewayType_Object = MibTableColumn
ccmGatewayType = _CcmGatewayType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 3),
    _CcmGatewayType_Type()
)
ccmGatewayType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayType.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayType.setDescription("The type of the gateway device. unknown(1): Unknown Gateway type other(2): Unidentified Gateway type ciscoAnalogAccess(3): Analog Access ciscoDigitalAccessPRI(4): Digital Access PRI ciscoDigitalAccessT1(5): Digital Access T1 ciscoDigitalAccessPRIPlus(6): Digital Access PRI Plus ciscoDigitalAccessWSX6608E1(7): Cat 6000 Digital Access E1 ciscoDigitalAccessWSX6608T1(8): Cat 6000 Digital Access T1 ciscoAnalogAccessWSX6624(9): Cat 6000 Analog Access FXS ciscoMGCPStation(10): MGCP Gateway ciscoDigitalAccessE1Plus(11): Digital Access E1 Plus ciscoDigitalAccessT1Plus(12): Digital Access T1 Plus ciscoDigitalAccessWSX6608PRI(13): Cat 6000 Digital Access PRI ciscoAnalogAccessWSX6612(14): Cat 6000 Analog Access FXO ciscoMGCPTrunk(15): MGCP Trunk ciscoVG200(16): VG200 cisco26XX(17): 26XX cisco362X(18): 362X cisco364X(19): 364X cisco366X(20): 366X ciscoCat4224VoiceGatewaySwitch(21): Cisco Catalyst 4224 Voice Gateway Switch ciscoCat4000AccessGatewayModule(22): Cisco Catalyst 4000 Access Gateway Module ciscoIAD2400(23): Cisco IAD2400 ciscoVGCEndPoint(24): Cisco VGC Phone ciscoVG224VG248Gateway(25): Cisco VGC Gateway ciscoVGCBox(26): Cisco VGC Box ciscoATA186(27): Cisco ATA 186 ciscoICS77XXMRP2XX(28): Cisco ICS77XX-MRP2XX ciscoICS77XXASI81(29): Cisco ICS77XX-ASI81 ciscoICS77XXASI160(30): Cisco ICS77XX-ASI160 ciscoSlotVGCPort(31): Cisco VGC Port ciscoCat6000AVVIDServModule(32): Cisco Catalyst 6000 AVVID Services Module ciscoWSX6600(33): WS-X6600 ciscoWSSVCCMMMS(34): Cisco WS-SVC-CMM-MS cisco3745(35): Cisco 3745 cisco3725(36): Cisco 3725 ciscoICS77XXMRP3XX(37): Cisco ICS77XX MRP3XX ciscoICS77XXMRP38FXS(38): Cisco ICS77XX MRP3 8FXS ciscoICS77XXMRP316FXS(39): Cisco ICS77XX MRP3 16FXS ciscoICS77XXMRP38FXOM1(40): Cisco ICS77XX MRP3 8FXO M1 cisco269X(41): Cisco 269X cisco1760(42): Cisco 1760 cisco1751(43): Cisco 1751 ciscoMGCPBRIPort(44) Cisco MGCP BRI Port.")


class _CcmGatewayDescription_Type(SnmpAdminString):
    """Custom type ccmGatewayDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcmGatewayDescription_Type.__name__ = "SnmpAdminString"
_CcmGatewayDescription_Object = MibTableColumn
ccmGatewayDescription = _CcmGatewayDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 4),
    _CcmGatewayDescription_Type()
)
ccmGatewayDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayDescription.setDescription("The description attached to the gateway device.")
_CcmGatewayStatus_Type = CcmDeviceStatus
_CcmGatewayStatus_Object = MibTableColumn
ccmGatewayStatus = _CcmGatewayStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 5),
    _CcmGatewayStatus_Type()
)
ccmGatewayStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayStatus.setDescription("The status of the gateway. The Gateway status changes from Unknown to Registered when the Gateway registers itself with the local CUCM.")
_CcmGatewayDevicePoolIndex_Type = CcmIndexOrZero
_CcmGatewayDevicePoolIndex_Object = MibTableColumn
ccmGatewayDevicePoolIndex = _CcmGatewayDevicePoolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 6),
    _CcmGatewayDevicePoolIndex_Type()
)
ccmGatewayDevicePoolIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayDevicePoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayDevicePoolIndex.setDescription("A positive value of this index is used to identify the Device Pool to which this Gateway entry belongs. A value of 0 indicates that the index to the Device Pool table is Unknown.")
_CcmGatewayInetAddressType_Type = InetAddressType
_CcmGatewayInetAddressType_Object = MibTableColumn
ccmGatewayInetAddressType = _CcmGatewayInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 7),
    _CcmGatewayInetAddressType_Type()
)
ccmGatewayInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayInetAddressType.setDescription("This object identifies the IP address type of the Gateway device. The value of this object is 'unknown(0)' if the IP address of a Gateway device is not available.")
_CcmGatewayInetAddress_Type = InetAddress
_CcmGatewayInetAddress_Object = MibTableColumn
ccmGatewayInetAddress = _CcmGatewayInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 8),
    _CcmGatewayInetAddress_Type()
)
ccmGatewayInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayInetAddress.setDescription("This object identifies last known IP Address of the gateway. If the IP address is not available then this object contains an empty string. The type of address for this is identified by ccmGatewayInetAddressType.")
_CcmGatewayProductId_Type = CcmDeviceProductId
_CcmGatewayProductId_Object = MibTableColumn
ccmGatewayProductId = _CcmGatewayProductId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 9),
    _CcmGatewayProductId_Type()
)
ccmGatewayProductId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayProductId.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayProductId.setDescription("The product identifier of the gateway device.")
_CcmGatewayStatusReason_Type = CcmDevFailCauseCode
_CcmGatewayStatusReason_Object = MibTableColumn
ccmGatewayStatusReason = _CcmGatewayStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 10),
    _CcmGatewayStatusReason_Type()
)
ccmGatewayStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayStatusReason.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmGatewayStatusReason.setDescription("The reason code associated with the gateway status change.")
_CcmGatewayTimeLastStatusUpdt_Type = DateAndTime
_CcmGatewayTimeLastStatusUpdt_Object = MibTableColumn
ccmGatewayTimeLastStatusUpdt = _CcmGatewayTimeLastStatusUpdt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 11),
    _CcmGatewayTimeLastStatusUpdt_Type()
)
ccmGatewayTimeLastStatusUpdt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayTimeLastStatusUpdt.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayTimeLastStatusUpdt.setDescription("The time the status of the gateway changed.")
_CcmGatewayTimeLastRegistered_Type = DateAndTime
_CcmGatewayTimeLastRegistered_Object = MibTableColumn
ccmGatewayTimeLastRegistered = _CcmGatewayTimeLastRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 12),
    _CcmGatewayTimeLastRegistered_Type()
)
ccmGatewayTimeLastRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayTimeLastRegistered.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayTimeLastRegistered.setDescription("The time the gateway last registered with the call manager.")


class _CcmGatewayDChannelStatus_Type(Integer32):
    """Custom type ccmGatewayDChannelStatus based on Integer32"""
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
        *(("active", 1),
          ("inActive", 2),
          ("unknown", 3),
          ("notApplicable", 4))
    )


_CcmGatewayDChannelStatus_Type.__name__ = "Integer32"
_CcmGatewayDChannelStatus_Object = MibTableColumn
ccmGatewayDChannelStatus = _CcmGatewayDChannelStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 13),
    _CcmGatewayDChannelStatus_Type()
)
ccmGatewayDChannelStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayDChannelStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayDChannelStatus.setDescription("The D-Channel status of the gateway. active(1): The D-Channel is up inActive(1): The D-Channel is down unknown(3): The D-Channel status is unknown notApplicable(4): The D-channel status is not applicable for this gateway.")


class _CcmGatewayDChannelNumber_Type(Integer32):
    """Custom type ccmGatewayDChannelNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 24),
    )


_CcmGatewayDChannelNumber_Type.__name__ = "Integer32"
_CcmGatewayDChannelNumber_Object = MibTableColumn
ccmGatewayDChannelNumber = _CcmGatewayDChannelNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 14),
    _CcmGatewayDChannelNumber_Type()
)
ccmGatewayDChannelNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayDChannelNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayDChannelNumber.setDescription("The D-Channel number of the gateway. A value of -1 in this field indicates that the DChannel number is not applicable for this gateway.")
_CcmGatewayProductTypeIndex_Type = CcmIndexOrZero
_CcmGatewayProductTypeIndex_Object = MibTableColumn
ccmGatewayProductTypeIndex = _CcmGatewayProductTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 15),
    _CcmGatewayProductTypeIndex_Type()
)
ccmGatewayProductTypeIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayProductTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayProductTypeIndex.setDescription("A positive value of this index is used to identify the related product type entry in the ccmProductTypeTable. A value of 0 indicates that the index to the ccmProductTypeTable is Unknown.")
_CcmGatewayUnregReason_Type = CcmDevUnregCauseCode
_CcmGatewayUnregReason_Object = MibTableColumn
ccmGatewayUnregReason = _CcmGatewayUnregReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 16),
    _CcmGatewayUnregReason_Type()
)
ccmGatewayUnregReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayUnregReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayUnregReason.setDescription("The reason code associated with unregistered gateway.")
_CcmGatewayRegFailReason_Type = CcmDevRegFailCauseCode
_CcmGatewayRegFailReason_Object = MibTableColumn
ccmGatewayRegFailReason = _CcmGatewayRegFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 3, 1, 1, 17),
    _CcmGatewayRegFailReason_Type()
)
ccmGatewayRegFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayRegFailReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayRegFailReason.setDescription("The reason code associated with registration failed gateway.")
_CcmGatewayTrunkInfo_ObjectIdentity = ObjectIdentity
ccmGatewayTrunkInfo = _CcmGatewayTrunkInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 4)
)
_CcmGatewayTrunkTable_Object = MibTable
ccmGatewayTrunkTable = _CcmGatewayTrunkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ccmGatewayTrunkTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayTrunkTable.setDescription("The table containing the list of all gateway trunks in a CCN system. When the local CUCM is restarted, this table will be refreshed.")
_CcmGatewayTrunkEntry_Object = MibTableRow
ccmGatewayTrunkEntry = _CcmGatewayTrunkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 4, 1, 1)
)
ccmGatewayTrunkEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmGatewayTrunkIndex"),
)
if mibBuilder.loadTexts:
    ccmGatewayTrunkEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayTrunkEntry.setDescription("An entry (conceptual row) in the gateway trunk table, one for each gateway trunk in a CCN system.")
_CcmGatewayTrunkIndex_Type = CcmIndex
_CcmGatewayTrunkIndex_Object = MibTableColumn
ccmGatewayTrunkIndex = _CcmGatewayTrunkIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 4, 1, 1, 1),
    _CcmGatewayTrunkIndex_Type()
)
ccmGatewayTrunkIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmGatewayTrunkIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayTrunkIndex.setDescription("An arbitrary integer, selected by the local CUCM, which uniquely identifies a Gateway trunk within the scope of a CallManager.")


class _CcmGatewayTrunkType_Type(Integer32):
    """Custom type ccmGatewayTrunkType based on Integer32"""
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
              14)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("trunkGroundStart", 3),
          ("trunkLoopStart", 4),
          ("trunkDID", 5),
          ("trunkPOTS", 6),
          ("trunkEM1", 7),
          ("trunkEM2", 8),
          ("trunkEM3", 9),
          ("trunkEM4", 10),
          ("trunkEM5", 11),
          ("analog", 12),
          ("pri", 13),
          ("bri", 14))
    )


_CcmGatewayTrunkType_Type.__name__ = "Integer32"
_CcmGatewayTrunkType_Object = MibTableColumn
ccmGatewayTrunkType = _CcmGatewayTrunkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 4, 1, 1, 2),
    _CcmGatewayTrunkType_Type()
)
ccmGatewayTrunkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayTrunkType.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayTrunkType.setDescription("The type of the gateway Trunk. unknown: Unknown Trunk other: Unidentified Trunk type trunkGroundStart: Provides Far-End Disconnect Supervision trunkLoopStart: Provides No Far-End Disconnect Supervision trunkDID: Direct Inward Dial trunkPOTS: Plain Old Telephone Service trunkEM1: E&M Type 1 trunkEM2: E&M Type 2 trunkEM3: E&M Type 3 trunkEM4: E&M Type 4 trunkEM5: E&M Type 5 analog: Analog pri: PRI bri: BRI.")


class _CcmGatewayTrunkName_Type(SnmpAdminString):
    """Custom type ccmGatewayTrunkName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmGatewayTrunkName_Type.__name__ = "SnmpAdminString"
_CcmGatewayTrunkName_Object = MibTableColumn
ccmGatewayTrunkName = _CcmGatewayTrunkName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 4, 1, 1, 3),
    _CcmGatewayTrunkName_Type()
)
ccmGatewayTrunkName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayTrunkName.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayTrunkName.setDescription("The name of the trunk.")
_CcmTrunkGatewayIndex_Type = CcmIndexOrZero
_CcmTrunkGatewayIndex_Object = MibTableColumn
ccmTrunkGatewayIndex = _CcmTrunkGatewayIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 4, 1, 1, 4),
    _CcmTrunkGatewayIndex_Type()
)
ccmTrunkGatewayIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmTrunkGatewayIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmTrunkGatewayIndex.setDescription("A positive value of this index is used to identify the Gateway to which this Trunk entry belongs. A value of 0 indicates that the index to the Gateway table is Unknown.")


class _CcmGatewayTrunkStatus_Type(Integer32):
    """Custom type ccmGatewayTrunkStatus based on Integer32"""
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
        *(("unknown", 1),
          ("up", 2),
          ("busy", 3),
          ("down", 4))
    )


_CcmGatewayTrunkStatus_Type.__name__ = "Integer32"
_CcmGatewayTrunkStatus_Object = MibTableColumn
ccmGatewayTrunkStatus = _CcmGatewayTrunkStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 4, 1, 1, 5),
    _CcmGatewayTrunkStatus_Type()
)
ccmGatewayTrunkStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayTrunkStatus.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayTrunkStatus.setDescription("The state of the trunk. The Trunk status changes from Unknown to Up when it registers itself with the local CUCM. unknown: Unknown state of Trunk up: Up and running, and is Idle with no calls busy: The trunk is in a Busy state down: The trunk is Down.")
_CcmGlobalInfo_ObjectIdentity = ObjectIdentity
ccmGlobalInfo = _CcmGlobalInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5)
)
_CcmActivePhones_Type = Counter32
_CcmActivePhones_Object = MibScalar
ccmActivePhones = _CcmActivePhones_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 1),
    _CcmActivePhones_Type()
)
ccmActivePhones.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmActivePhones.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmActivePhones.setDescription("The number of phones connected to this CM and actively in communication (via keepalives) with this CallManager.")
_CcmInActivePhones_Type = Counter32
_CcmInActivePhones_Object = MibScalar
ccmInActivePhones = _CcmInActivePhones_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 2),
    _CcmInActivePhones_Type()
)
ccmInActivePhones.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmInActivePhones.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmInActivePhones.setDescription("The number of phones that are registered with the Call Manager but have lost contact with the CallManager. The phones are said to have lost contact with the CallManager if the CallManager does not receive any keepalives.")
_CcmActiveGateways_Type = Counter32
_CcmActiveGateways_Object = MibScalar
ccmActiveGateways = _CcmActiveGateways_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 3),
    _CcmActiveGateways_Type()
)
ccmActiveGateways.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmActiveGateways.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmActiveGateways.setDescription("The number of gateways configured with this CallManager and actively in communication (via keepalives) with the Call Manager.")
_CcmInActiveGateways_Type = Counter32
_CcmInActiveGateways_Object = MibScalar
ccmInActiveGateways = _CcmInActiveGateways_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 4),
    _CcmInActiveGateways_Type()
)
ccmInActiveGateways.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmInActiveGateways.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmInActiveGateways.setDescription("The number of gateways that are registered with the Call Manager but have lost contact with the CallManager. The gateways are said to have lost contact with the CallManager if the CallManager does not receive any keepalives.")
_CcmRegisteredPhones_Type = Counter32
_CcmRegisteredPhones_Object = MibScalar
ccmRegisteredPhones = _CcmRegisteredPhones_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 5),
    _CcmRegisteredPhones_Type()
)
ccmRegisteredPhones.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRegisteredPhones.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegisteredPhones.setDescription("The number of phones that are registered and actively in communication with the local call manager.")
_CcmUnregisteredPhones_Type = Counter32
_CcmUnregisteredPhones_Object = MibScalar
ccmUnregisteredPhones = _CcmUnregisteredPhones_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 6),
    _CcmUnregisteredPhones_Type()
)
ccmUnregisteredPhones.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmUnregisteredPhones.setStatus("current")
if mibBuilder.loadTexts:
    ccmUnregisteredPhones.setDescription("The number of phone that are unregistered or have lost contact with the local call manager.")
_CcmRejectedPhones_Type = Counter32
_CcmRejectedPhones_Object = MibScalar
ccmRejectedPhones = _CcmRejectedPhones_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 7),
    _CcmRejectedPhones_Type()
)
ccmRejectedPhones.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRejectedPhones.setStatus("current")
if mibBuilder.loadTexts:
    ccmRejectedPhones.setDescription("The number of phones whose registration requests were rejected by the local call manager.")
_CcmRegisteredGateways_Type = Counter32
_CcmRegisteredGateways_Object = MibScalar
ccmRegisteredGateways = _CcmRegisteredGateways_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 8),
    _CcmRegisteredGateways_Type()
)
ccmRegisteredGateways.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRegisteredGateways.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegisteredGateways.setDescription("The number of gateways that are registered and actively in communication with the local call manager.")
_CcmUnregisteredGateways_Type = Counter32
_CcmUnregisteredGateways_Object = MibScalar
ccmUnregisteredGateways = _CcmUnregisteredGateways_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 9),
    _CcmUnregisteredGateways_Type()
)
ccmUnregisteredGateways.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmUnregisteredGateways.setStatus("current")
if mibBuilder.loadTexts:
    ccmUnregisteredGateways.setDescription("The number of gateways that are unregistered or have lost contact with the local call manager.")
_CcmRejectedGateways_Type = Counter32
_CcmRejectedGateways_Object = MibScalar
ccmRejectedGateways = _CcmRejectedGateways_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 10),
    _CcmRejectedGateways_Type()
)
ccmRejectedGateways.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRejectedGateways.setStatus("current")
if mibBuilder.loadTexts:
    ccmRejectedGateways.setDescription("The number of gateways whose registration requests were rejected by the local call manager.")
_CcmRegisteredMediaDevices_Type = Counter32
_CcmRegisteredMediaDevices_Object = MibScalar
ccmRegisteredMediaDevices = _CcmRegisteredMediaDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 11),
    _CcmRegisteredMediaDevices_Type()
)
ccmRegisteredMediaDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRegisteredMediaDevices.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegisteredMediaDevices.setDescription("The number of media devices that are registered and actively in communication with the local call manager.")
_CcmUnregisteredMediaDevices_Type = Counter32
_CcmUnregisteredMediaDevices_Object = MibScalar
ccmUnregisteredMediaDevices = _CcmUnregisteredMediaDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 12),
    _CcmUnregisteredMediaDevices_Type()
)
ccmUnregisteredMediaDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmUnregisteredMediaDevices.setStatus("current")
if mibBuilder.loadTexts:
    ccmUnregisteredMediaDevices.setDescription("The number of media devices that are unregistered or have lost contact with the local call manager.")
_CcmRejectedMediaDevices_Type = Counter32
_CcmRejectedMediaDevices_Object = MibScalar
ccmRejectedMediaDevices = _CcmRejectedMediaDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 13),
    _CcmRejectedMediaDevices_Type()
)
ccmRejectedMediaDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRejectedMediaDevices.setStatus("current")
if mibBuilder.loadTexts:
    ccmRejectedMediaDevices.setDescription("The number of media devices whose registration requests were rejected by the local call manager.")
_CcmRegisteredCTIDevices_Type = Counter32
_CcmRegisteredCTIDevices_Object = MibScalar
ccmRegisteredCTIDevices = _CcmRegisteredCTIDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 14),
    _CcmRegisteredCTIDevices_Type()
)
ccmRegisteredCTIDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRegisteredCTIDevices.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegisteredCTIDevices.setDescription("The number of CTI devices that are registered and actively in communication with the local call manager.")
_CcmUnregisteredCTIDevices_Type = Counter32
_CcmUnregisteredCTIDevices_Object = MibScalar
ccmUnregisteredCTIDevices = _CcmUnregisteredCTIDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 15),
    _CcmUnregisteredCTIDevices_Type()
)
ccmUnregisteredCTIDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmUnregisteredCTIDevices.setStatus("current")
if mibBuilder.loadTexts:
    ccmUnregisteredCTIDevices.setDescription("The number of CTI devices that are unregistered or have lost contact with the local call manager.")
_CcmRejectedCTIDevices_Type = Counter32
_CcmRejectedCTIDevices_Object = MibScalar
ccmRejectedCTIDevices = _CcmRejectedCTIDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 16),
    _CcmRejectedCTIDevices_Type()
)
ccmRejectedCTIDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRejectedCTIDevices.setStatus("current")
if mibBuilder.loadTexts:
    ccmRejectedCTIDevices.setDescription("The number of CTI devices whose registration requests were rejected by the local call manager.")
_CcmRegisteredVoiceMailDevices_Type = Counter32
_CcmRegisteredVoiceMailDevices_Object = MibScalar
ccmRegisteredVoiceMailDevices = _CcmRegisteredVoiceMailDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 17),
    _CcmRegisteredVoiceMailDevices_Type()
)
ccmRegisteredVoiceMailDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRegisteredVoiceMailDevices.setStatus("current")
if mibBuilder.loadTexts:
    ccmRegisteredVoiceMailDevices.setDescription("The number of voice messaging devices that are registered and actively in communication with the local call manager.")
_CcmUnregisteredVoiceMailDevices_Type = Counter32
_CcmUnregisteredVoiceMailDevices_Object = MibScalar
ccmUnregisteredVoiceMailDevices = _CcmUnregisteredVoiceMailDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 18),
    _CcmUnregisteredVoiceMailDevices_Type()
)
ccmUnregisteredVoiceMailDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmUnregisteredVoiceMailDevices.setStatus("current")
if mibBuilder.loadTexts:
    ccmUnregisteredVoiceMailDevices.setDescription("The number of voice messaging devices that are unregistered or have lost contact with the local call manager.")
_CcmRejectedVoiceMailDevices_Type = Counter32
_CcmRejectedVoiceMailDevices_Object = MibScalar
ccmRejectedVoiceMailDevices = _CcmRejectedVoiceMailDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 19),
    _CcmRejectedVoiceMailDevices_Type()
)
ccmRejectedVoiceMailDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmRejectedVoiceMailDevices.setStatus("current")
if mibBuilder.loadTexts:
    ccmRejectedVoiceMailDevices.setDescription("The number of voice messaging devices whose registration requests were rejected by the local call manager.")
_CcmCallManagerStartTime_Type = DateAndTime
_CcmCallManagerStartTime_Object = MibScalar
ccmCallManagerStartTime = _CcmCallManagerStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 20),
    _CcmCallManagerStartTime_Type()
)
ccmCallManagerStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCallManagerStartTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallManagerStartTime.setDescription("The last time the local call manager service started. This is available only when the local call manager is up and running.")


class _CcmPhoneTableStateId_Type(Integer32):
    """Custom type ccmPhoneTableStateId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CcmPhoneTableStateId_Type.__name__ = "Integer32"
_CcmPhoneTableStateId_Object = MibScalar
ccmPhoneTableStateId = _CcmPhoneTableStateId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 21),
    _CcmPhoneTableStateId_Type()
)
ccmPhoneTableStateId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneTableStateId.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneTableStateId.setDescription("The current state of ccmPhoneTable. The initial value of this object is 0 and it will be incremented every time when there is a change (addition/deletion/modification) to the ccmPhoneTable. This value and ccmCallManagerStartTime should be used together to find if the table has changed or not. When the call manager is restarted, this will be reset to 0.")


class _CcmPhoneExtensionTableStateId_Type(Integer32):
    """Custom type ccmPhoneExtensionTableStateId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CcmPhoneExtensionTableStateId_Type.__name__ = "Integer32"
_CcmPhoneExtensionTableStateId_Object = MibScalar
ccmPhoneExtensionTableStateId = _CcmPhoneExtensionTableStateId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 22),
    _CcmPhoneExtensionTableStateId_Type()
)
ccmPhoneExtensionTableStateId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneExtensionTableStateId.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneExtensionTableStateId.setDescription("The current state of ccmPhoneExtensionTable. The initial value of this object is 0 and it will be incremented every time when there is a change (addition/deletion/modification) to the ccmPhoneExtensionTable. This value and ccmCallManagerStartTime should be used together to find if the table has changed or not. When the call manager is restarted, this will be reset to 0.")


class _CcmPhoneStatusUpdateTableStateId_Type(Integer32):
    """Custom type ccmPhoneStatusUpdateTableStateId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CcmPhoneStatusUpdateTableStateId_Type.__name__ = "Integer32"
_CcmPhoneStatusUpdateTableStateId_Object = MibScalar
ccmPhoneStatusUpdateTableStateId = _CcmPhoneStatusUpdateTableStateId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 23),
    _CcmPhoneStatusUpdateTableStateId_Type()
)
ccmPhoneStatusUpdateTableStateId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateTableStateId.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateTableStateId.setDescription("The current state of ccmPhoneStatusUpdateTable. The initial value of this object is 0 and it will be incremented every time when there is a change (addition/deletion/modification) to the ccmPhoneStatusUpdateTable. This value and sysUpTime should be used together to find if the table has changed or not. When the SNMP service is restarted this value will be reset to 0.")


class _CcmGatewayTableStateId_Type(Integer32):
    """Custom type ccmGatewayTableStateId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CcmGatewayTableStateId_Type.__name__ = "Integer32"
_CcmGatewayTableStateId_Object = MibScalar
ccmGatewayTableStateId = _CcmGatewayTableStateId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 24),
    _CcmGatewayTableStateId_Type()
)
ccmGatewayTableStateId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatewayTableStateId.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayTableStateId.setDescription("The current state of ccmGatewayTable. The initial value of this object is 0 and it will be incremented every time when there is a change (addition/deletion/modification) to the ccmGatewayTable. This value and ccmCallManagerStartTime should be used together to find if the table has changed or not. When the call manager is restarted, this will be reset to 0.")


class _CcmCTIDeviceTableStateId_Type(Integer32):
    """Custom type ccmCTIDeviceTableStateId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CcmCTIDeviceTableStateId_Type.__name__ = "Integer32"
_CcmCTIDeviceTableStateId_Object = MibScalar
ccmCTIDeviceTableStateId = _CcmCTIDeviceTableStateId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 25),
    _CcmCTIDeviceTableStateId_Type()
)
ccmCTIDeviceTableStateId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceTableStateId.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceTableStateId.setDescription("The current state of ccmCTIDeviceTable. The initial value of this object is 0 and it will be incremented every time when there is a change (addition/deletion/modification) to the ccmCTIDeviceTable. This value and ccmCallManagerStartTime should be used together to find if the table has changed or not. When the call manager is restarted, this will be reset to 0.")


class _CcmCTIDeviceDirNumTableStateId_Type(Integer32):
    """Custom type ccmCTIDeviceDirNumTableStateId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CcmCTIDeviceDirNumTableStateId_Type.__name__ = "Integer32"
_CcmCTIDeviceDirNumTableStateId_Object = MibScalar
ccmCTIDeviceDirNumTableStateId = _CcmCTIDeviceDirNumTableStateId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 26),
    _CcmCTIDeviceDirNumTableStateId_Type()
)
ccmCTIDeviceDirNumTableStateId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceDirNumTableStateId.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceDirNumTableStateId.setDescription("The current state of ccmCTIDeviceDirNumTable. The initial value of this object is 0 and it will be incremented every time when there is a change (addition/deletion/modification) to the ccmCTIDeviceDirNumTable. This value and ccmCallManagerStartTime should be used together to find if the table has changed or not. When the call manager is restarted, this will be reset to 0.")
_CcmPhStatUpdtTblLastAddedIndex_Type = CcmIndexOrZero
_CcmPhStatUpdtTblLastAddedIndex_Object = MibScalar
ccmPhStatUpdtTblLastAddedIndex = _CcmPhStatUpdtTblLastAddedIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 27),
    _CcmPhStatUpdtTblLastAddedIndex_Type()
)
ccmPhStatUpdtTblLastAddedIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhStatUpdtTblLastAddedIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhStatUpdtTblLastAddedIndex.setDescription("The ccmPhoneStatusUpdateIndex value of the last entry that was added to the ccmPhoneStatusUpdateTable. This value together with sysUpTime can be used by the manager applications to identify the new entries in the ccmPhoneStatusUpdateTable since their last poll. This value need not be the same as the highest index in the ccmPhoneStatusUpdateTable as the index could have wrapped around. The initial value of this object is 0 which indicates that there has been no entries added to this table. When the SNMP service is restarted this value will be reset to 0.")
_CcmPhFailedTblLastAddedIndex_Type = CcmIndexOrZero
_CcmPhFailedTblLastAddedIndex_Object = MibScalar
ccmPhFailedTblLastAddedIndex = _CcmPhFailedTblLastAddedIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 28),
    _CcmPhFailedTblLastAddedIndex_Type()
)
ccmPhFailedTblLastAddedIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPhFailedTblLastAddedIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhFailedTblLastAddedIndex.setDescription("The ccmPhoneFailedIndex value of the last entry that was added to the ccmPhoneFailedTable. This value together with sysUpTime can be used by the manager applications to identify the new entries in the ccmPhoneFailedTable since their last poll. This value need not be the same as the highest index in the ccmPhoneFailedTable as the index could have wrapped around. The initial value of this object is 0 which indicates that there has been no entries added to this table. When the SNMP service is restarted this value will be reset to 0.")


class _CcmSystemVersion_Type(SnmpAdminString):
    """Custom type ccmSystemVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmSystemVersion_Type.__name__ = "SnmpAdminString"
_CcmSystemVersion_Object = MibScalar
ccmSystemVersion = _CcmSystemVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 29),
    _CcmSystemVersion_Type()
)
ccmSystemVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSystemVersion.setStatus("current")
if mibBuilder.loadTexts:
    ccmSystemVersion.setDescription("The installed version of the local call manager system.")


class _CcmInstallationId_Type(SnmpAdminString):
    """Custom type ccmInstallationId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmInstallationId_Type.__name__ = "SnmpAdminString"
_CcmInstallationId_Object = MibScalar
ccmInstallationId = _CcmInstallationId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 30),
    _CcmInstallationId_Type()
)
ccmInstallationId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmInstallationId.setStatus("current")
if mibBuilder.loadTexts:
    ccmInstallationId.setDescription("The installation component identifier of the local call manager component(ccm.exe).")
_CcmPartiallyRegisteredPhones_Type = Counter32
_CcmPartiallyRegisteredPhones_Object = MibScalar
ccmPartiallyRegisteredPhones = _CcmPartiallyRegisteredPhones_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 31),
    _CcmPartiallyRegisteredPhones_Type()
)
ccmPartiallyRegisteredPhones.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmPartiallyRegisteredPhones.setStatus("current")
if mibBuilder.loadTexts:
    ccmPartiallyRegisteredPhones.setDescription("The number of phones that are partially registered with the local call manager.")


class _CcmH323TableEntries_Type(Integer32):
    """Custom type ccmH323TableEntries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CcmH323TableEntries_Type.__name__ = "Integer32"
_CcmH323TableEntries_Object = MibScalar
ccmH323TableEntries = _CcmH323TableEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 32),
    _CcmH323TableEntries_Type()
)
ccmH323TableEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323TableEntries.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323TableEntries.setDescription("The current number of entries in ccmH323DeviceTable. The initial value of this object is 0 and it will be incremented everytime when there is an addition to the ccmH323DeviceTable. When the call manager is restarted, this will be reset to 0.")


class _CcmSIPTableEntries_Type(Integer32):
    """Custom type ccmSIPTableEntries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CcmSIPTableEntries_Type.__name__ = "Integer32"
_CcmSIPTableEntries_Object = MibScalar
ccmSIPTableEntries = _CcmSIPTableEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 5, 33),
    _CcmSIPTableEntries_Type()
)
ccmSIPTableEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPTableEntries.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPTableEntries.setDescription("The current number of entries in ccmSIPDeviceTable. The initial value of this object is 0 and it will be incremented everytime when there is an addition to the ccmSIPDeviceTable. When the call manager is restarted, this will be reset to 0.")
_CcmMediaDeviceInfo_ObjectIdentity = ObjectIdentity
ccmMediaDeviceInfo = _CcmMediaDeviceInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6)
)
_CcmMediaDeviceTable_Object = MibTable
ccmMediaDeviceTable = _CcmMediaDeviceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1)
)
if mibBuilder.loadTexts:
    ccmMediaDeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceTable.setDescription("The table containing a list of all Media Devices which have tried to register with the local CUCM at least once. When the local CUCM is restarted, this table will be refreshed.")
_CcmMediaDeviceEntry_Object = MibTableRow
ccmMediaDeviceEntry = _CcmMediaDeviceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1)
)
ccmMediaDeviceEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmMediaDeviceIndex"),
)
if mibBuilder.loadTexts:
    ccmMediaDeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceEntry.setDescription("An entry (conceptual row) in the MediaDevice Table, containing the information about a particular Media Resource device.")
_CcmMediaDeviceIndex_Type = CcmIndex
_CcmMediaDeviceIndex_Object = MibTableColumn
ccmMediaDeviceIndex = _CcmMediaDeviceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 1),
    _CcmMediaDeviceIndex_Type()
)
ccmMediaDeviceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmMediaDeviceIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceIndex.setDescription("An arbitrary integer, selected by the local CUCM, which identifies a Media Device entry in the table.")


class _CcmMediaDeviceName_Type(SnmpAdminString):
    """Custom type ccmMediaDeviceName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmMediaDeviceName_Type.__name__ = "SnmpAdminString"
_CcmMediaDeviceName_Object = MibTableColumn
ccmMediaDeviceName = _CcmMediaDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 2),
    _CcmMediaDeviceName_Type()
)
ccmMediaDeviceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceName.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceName.setDescription("This is the device name assigned to the Media Device. This name is assigned when a new device of this type is added to the CallManager.")


class _CcmMediaDeviceType_Type(Integer32):
    """Custom type ccmMediaDeviceType based on Integer32"""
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
              14)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("ciscoMediaTerminPointWSX6608", 2),
          ("ciscoConfBridgeWSX6608", 3),
          ("ciscoSwMediaTerminationPoint", 4),
          ("ciscoSwConfBridge", 5),
          ("ciscoMusicOnHold", 6),
          ("ciscoToneAnnouncementPlayer", 7),
          ("ciscoConfBridgeWSSVCCMM", 8),
          ("ciscoMediaServerWSSVCCMMMS", 9),
          ("ciscoMTPWSSVCCMM", 10),
          ("ciscoIOSSWMTPHDV2", 11),
          ("ciscoIOSConfBridgeHDV2", 12),
          ("ciscoIOSMTPHDV2", 13),
          ("ciscoVCBIPVC35XX", 14))
    )


_CcmMediaDeviceType_Type.__name__ = "Integer32"
_CcmMediaDeviceType_Object = MibTableColumn
ccmMediaDeviceType = _CcmMediaDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 3),
    _CcmMediaDeviceType_Type()
)
ccmMediaDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceType.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmMediaDeviceType.setDescription("The type of Media Device. unknown(1): Unknown Media Device ciscoMediaTerminPointWSX6608(2): Hardware based Media Termination Point WSX6608 ciscoConfBridgeWSX6608(3): Hardware based Conference Bridge WSX6608 ciscoSwMediaTerminationPoint(4): Software based Media Termination Point ciscoSwConfBridge(5): Software based Conference Bridge ciscoMusicOnHold(6): Music on Hold Server ciscoToneAnnouncementPlayer(7): Tone Announcement Player ciscoConfBridgeWSSVCCMM(8): Conference Bridge WS-SVC-CMM ciscoMediaServerWSSVCCMMMS(9): Media Server WS-SVC-CMM-MS ciscoMTPWSSVCCMM(10): Media Termination Point WS-SVC-CMM ciscoIOSSWMTPHDV2(11): IOS Software Media Termination Point HDV2 ciscoIOSConfBridgeHDV2(12): IOS Conference Bridge HDV2 ciscoIOSMTPHDV2(13): IOS Media Termination Point HDV2 ciscoVCBIPVC35XX(14): Video Conference Bridge IPVC 35XX.")


class _CcmMediaDeviceDescription_Type(SnmpAdminString):
    """Custom type ccmMediaDeviceDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmMediaDeviceDescription_Type.__name__ = "SnmpAdminString"
_CcmMediaDeviceDescription_Object = MibTableColumn
ccmMediaDeviceDescription = _CcmMediaDeviceDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 4),
    _CcmMediaDeviceDescription_Type()
)
ccmMediaDeviceDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceDescription.setDescription("A description of the Media Device. This description is given when the device is configured in the CUCM.")
_CcmMediaDeviceStatus_Type = CcmDeviceStatus
_CcmMediaDeviceStatus_Object = MibTableColumn
ccmMediaDeviceStatus = _CcmMediaDeviceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 5),
    _CcmMediaDeviceStatus_Type()
)
ccmMediaDeviceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceStatus.setDescription("The status of the Media Device. The status changes from unknown to registered when it registers itself with the local CUCM.")
_CcmMediaDeviceDevicePoolIndex_Type = CcmIndexOrZero
_CcmMediaDeviceDevicePoolIndex_Object = MibTableColumn
ccmMediaDeviceDevicePoolIndex = _CcmMediaDeviceDevicePoolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 6),
    _CcmMediaDeviceDevicePoolIndex_Type()
)
ccmMediaDeviceDevicePoolIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceDevicePoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceDevicePoolIndex.setDescription("A positive value of this index is used to identify the Device Pool to which this MediaDevice entry belongs. A value of 0 indicates that the index to the Device Pool table is Unknown.")
_CcmMediaDeviceInetAddressType_Type = InetAddressType
_CcmMediaDeviceInetAddressType_Object = MibTableColumn
ccmMediaDeviceInetAddressType = _CcmMediaDeviceInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 7),
    _CcmMediaDeviceInetAddressType_Type()
)
ccmMediaDeviceInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceInetAddressType.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmMediaDeviceInetAddressType.setDescription("This object identifies the IP address type of the Media Device. The value of this object is 'unknown(0)' if the IP address of a Media Device is not available.")
_CcmMediaDeviceInetAddress_Type = InetAddress
_CcmMediaDeviceInetAddress_Object = MibTableColumn
ccmMediaDeviceInetAddress = _CcmMediaDeviceInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 8),
    _CcmMediaDeviceInetAddress_Type()
)
ccmMediaDeviceInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceInetAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmMediaDeviceInetAddress.setDescription("This object identifies last known IP Address of the Media Device. If the IP Address is not available then this object contains an empty string. The type of address for this is identified by ccmMediaDeviceInetAddressType.")
_CcmMediaDeviceStatusReason_Type = CcmDevFailCauseCode
_CcmMediaDeviceStatusReason_Object = MibTableColumn
ccmMediaDeviceStatusReason = _CcmMediaDeviceStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 9),
    _CcmMediaDeviceStatusReason_Type()
)
ccmMediaDeviceStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceStatusReason.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmMediaDeviceStatusReason.setDescription("The reason code associated with the media device status change.")
_CcmMediaDeviceTimeLastStatusUpdt_Type = DateAndTime
_CcmMediaDeviceTimeLastStatusUpdt_Object = MibTableColumn
ccmMediaDeviceTimeLastStatusUpdt = _CcmMediaDeviceTimeLastStatusUpdt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 10),
    _CcmMediaDeviceTimeLastStatusUpdt_Type()
)
ccmMediaDeviceTimeLastStatusUpdt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceTimeLastStatusUpdt.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceTimeLastStatusUpdt.setDescription("The time the status of the media device changed.")
_CcmMediaDeviceTimeLastRegistered_Type = DateAndTime
_CcmMediaDeviceTimeLastRegistered_Object = MibTableColumn
ccmMediaDeviceTimeLastRegistered = _CcmMediaDeviceTimeLastRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 11),
    _CcmMediaDeviceTimeLastRegistered_Type()
)
ccmMediaDeviceTimeLastRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceTimeLastRegistered.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceTimeLastRegistered.setDescription("The time the media device last registered with the call manager.")
_CcmMediaDeviceProductTypeIndex_Type = CcmIndexOrZero
_CcmMediaDeviceProductTypeIndex_Object = MibTableColumn
ccmMediaDeviceProductTypeIndex = _CcmMediaDeviceProductTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 12),
    _CcmMediaDeviceProductTypeIndex_Type()
)
ccmMediaDeviceProductTypeIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceProductTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceProductTypeIndex.setDescription("A positive value of this index is used to identify the related product type entry in the ccmProductTypeTable. A value of 0 indicates that the index to the ccmProductTypeTable is Unknown.")
_CcmMediaDeviceInetAddressIPv4_Type = InetAddressIPv4
_CcmMediaDeviceInetAddressIPv4_Object = MibTableColumn
ccmMediaDeviceInetAddressIPv4 = _CcmMediaDeviceInetAddressIPv4_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 13),
    _CcmMediaDeviceInetAddressIPv4_Type()
)
ccmMediaDeviceInetAddressIPv4.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceInetAddressIPv4.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceInetAddressIPv4.setDescription("This object identifies the last known primary IPv4 address of the Media Device. This object contains value zero if IPV4 address is not available")
_CcmMediaDeviceInetAddressIPv6_Type = InetAddressIPv6
_CcmMediaDeviceInetAddressIPv6_Object = MibTableColumn
ccmMediaDeviceInetAddressIPv6 = _CcmMediaDeviceInetAddressIPv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 14),
    _CcmMediaDeviceInetAddressIPv6_Type()
)
ccmMediaDeviceInetAddressIPv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceInetAddressIPv6.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceInetAddressIPv6.setDescription("This object identifies the last known primary IPv6 address of the Media Device. This object contains value zero if IPV6 address is not available.")
_CcmMediaDeviceUnregReason_Type = CcmDevUnregCauseCode
_CcmMediaDeviceUnregReason_Object = MibTableColumn
ccmMediaDeviceUnregReason = _CcmMediaDeviceUnregReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 15),
    _CcmMediaDeviceUnregReason_Type()
)
ccmMediaDeviceUnregReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceUnregReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceUnregReason.setDescription("The reason code associated with unregistered Media Device.")
_CcmMediaDeviceRegFailReason_Type = CcmDevRegFailCauseCode
_CcmMediaDeviceRegFailReason_Object = MibTableColumn
ccmMediaDeviceRegFailReason = _CcmMediaDeviceRegFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 6, 1, 1, 16),
    _CcmMediaDeviceRegFailReason_Type()
)
ccmMediaDeviceRegFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMediaDeviceRegFailReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceRegFailReason.setDescription("The reason code associated with registration failed Media Device.")
_CcmGatekeeperInfo_ObjectIdentity = ObjectIdentity
ccmGatekeeperInfo = _CcmGatekeeperInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7)
)
_CcmGatekeeperTable_Object = MibTable
ccmGatekeeperTable = _CcmGatekeeperTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7, 1)
)
if mibBuilder.loadTexts:
    ccmGatekeeperTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperTable.setDescription("The table containing a list of all Gatekeepers to which the local CUCM has tried to register at least once. When the local CUCM is restarted, this table will be refreshed.")
_CcmGatekeeperEntry_Object = MibTableRow
ccmGatekeeperEntry = _CcmGatekeeperEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7, 1, 1)
)
ccmGatekeeperEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmGatekeeperIndex"),
)
if mibBuilder.loadTexts:
    ccmGatekeeperEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperEntry.setDescription("An entry (conceptual row) in the Gatekeeper Table, containing the information about a particular Gatekeeper that the local call manager tried to register with.")
_CcmGatekeeperIndex_Type = CcmIndex
_CcmGatekeeperIndex_Object = MibTableColumn
ccmGatekeeperIndex = _CcmGatekeeperIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7, 1, 1, 1),
    _CcmGatekeeperIndex_Type()
)
ccmGatekeeperIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmGatekeeperIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperIndex.setDescription("An arbitrary integer, selected by the local CUCM, which identifies a Gatekeeper entry in the table.")


class _CcmGatekeeperName_Type(SnmpAdminString):
    """Custom type ccmGatekeeperName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmGatekeeperName_Type.__name__ = "SnmpAdminString"
_CcmGatekeeperName_Object = MibTableColumn
ccmGatekeeperName = _CcmGatekeeperName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7, 1, 1, 2),
    _CcmGatekeeperName_Type()
)
ccmGatekeeperName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatekeeperName.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperName.setDescription("This is the Gatekeeper name assigned to the Gatekeeper. This name is assigned when a new device of type Gatekeeper is added to the CallManager.")


class _CcmGatekeeperType_Type(Integer32):
    """Custom type ccmGatekeeperType based on Integer32"""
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
        *(("unknown", 1),
          ("other", 2),
          ("terminal", 3),
          ("gateway", 4))
    )


_CcmGatekeeperType_Type.__name__ = "Integer32"
_CcmGatekeeperType_Object = MibTableColumn
ccmGatekeeperType = _CcmGatekeeperType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7, 1, 1, 3),
    _CcmGatekeeperType_Type()
)
ccmGatekeeperType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatekeeperType.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperType.setDescription("The type of Gatekeeper. unknown: Unknown Gatekeeper other: Unidentified Gatekeeper terminal: Terminal gateway: Gateway.")


class _CcmGatekeeperDescription_Type(SnmpAdminString):
    """Custom type ccmGatekeeperDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmGatekeeperDescription_Type.__name__ = "SnmpAdminString"
_CcmGatekeeperDescription_Object = MibTableColumn
ccmGatekeeperDescription = _CcmGatekeeperDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7, 1, 1, 4),
    _CcmGatekeeperDescription_Type()
)
ccmGatekeeperDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatekeeperDescription.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperDescription.setDescription("A description of the Gatekeeper. This description is given when the Gatekeeper is configured in the CUCM.")


class _CcmGatekeeperStatus_Type(Integer32):
    """Custom type ccmGatekeeperStatus based on Integer32"""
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
        *(("unknown", 1),
          ("registered", 2),
          ("unregistered", 3),
          ("rejected", 4))
    )


_CcmGatekeeperStatus_Type.__name__ = "Integer32"
_CcmGatekeeperStatus_Object = MibTableColumn
ccmGatekeeperStatus = _CcmGatekeeperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7, 1, 1, 5),
    _CcmGatekeeperStatus_Type()
)
ccmGatekeeperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatekeeperStatus.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperStatus.setDescription("The local call manager registration status with the Gatekeeper. The status changes from unknown to registered when the local call manager successfully registers itself with the gatekeeper. unknown: The registration status of the call manager with the gatekeeper is unknown registered: The local call manager has registered with the gatekeeper successfully unregistered: The local call manager is no longer registered with the gatekeeper rejected: Registration request from the local call manager was rejected by the gatekeeper.")
_CcmGatekeeperDevicePoolIndex_Type = CcmIndexOrZero
_CcmGatekeeperDevicePoolIndex_Object = MibTableColumn
ccmGatekeeperDevicePoolIndex = _CcmGatekeeperDevicePoolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7, 1, 1, 6),
    _CcmGatekeeperDevicePoolIndex_Type()
)
ccmGatekeeperDevicePoolIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatekeeperDevicePoolIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperDevicePoolIndex.setDescription("A positive value of this index is used to identify the Device Pool to which this Gatekeeper entry belongs. A value of 0 indicates that the index to the Device Pool table is Unknown.")
_CcmGatekeeperInetAddressType_Type = InetAddressType
_CcmGatekeeperInetAddressType_Object = MibTableColumn
ccmGatekeeperInetAddressType = _CcmGatekeeperInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7, 1, 1, 7),
    _CcmGatekeeperInetAddressType_Type()
)
ccmGatekeeperInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatekeeperInetAddressType.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperInetAddressType.setDescription("This object identifies the IP address type of the Gatekeeper. The value of this object is 'unknown(0)' if the IP address of a Gatekeeper is not available.")
_CcmGatekeeperInetAddress_Type = InetAddress
_CcmGatekeeperInetAddress_Object = MibTableColumn
ccmGatekeeperInetAddress = _CcmGatekeeperInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 7, 1, 1, 8),
    _CcmGatekeeperInetAddress_Type()
)
ccmGatekeeperInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmGatekeeperInetAddress.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperInetAddress.setDescription("This object identifies last known IP Address of the gatekeeper. If the IP address is not available then this object contains an empty string. The type of address for this is identified by ccmGatekeeperInetAddressType.")
_CcmCTIDeviceInfo_ObjectIdentity = ObjectIdentity
ccmCTIDeviceInfo = _CcmCTIDeviceInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8)
)
_CcmCTIDeviceTable_Object = MibTable
ccmCTIDeviceTable = _CcmCTIDeviceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1)
)
if mibBuilder.loadTexts:
    ccmCTIDeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceTable.setDescription("The table containing a list of all CTI (Computer Telephony Integration) Devices which have tried to register with the local CUCM at least once. When the local CUCM is restarted, this table will be refreshed.")
_CcmCTIDeviceEntry_Object = MibTableRow
ccmCTIDeviceEntry = _CcmCTIDeviceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1)
)
ccmCTIDeviceEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmCTIDeviceIndex"),
)
if mibBuilder.loadTexts:
    ccmCTIDeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceEntry.setDescription("An entry (conceptual row) in the CTIDevice Table, containing the information about a particular CTI Device.")
_CcmCTIDeviceIndex_Type = CcmIndex
_CcmCTIDeviceIndex_Object = MibTableColumn
ccmCTIDeviceIndex = _CcmCTIDeviceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 1),
    _CcmCTIDeviceIndex_Type()
)
ccmCTIDeviceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmCTIDeviceIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceIndex.setDescription("An arbitrary integer, selected by the local CUCM, which identifies a CTI Device entry in the table.")


class _CcmCTIDeviceName_Type(SnmpAdminString):
    """Custom type ccmCTIDeviceName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CcmCTIDeviceName_Type.__name__ = "SnmpAdminString"
_CcmCTIDeviceName_Object = MibTableColumn
ccmCTIDeviceName = _CcmCTIDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 2),
    _CcmCTIDeviceName_Type()
)
ccmCTIDeviceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceName.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceName.setDescription("The name of the CTI Device. This name is assigned to the CTI Device when it is added to the CallManager.")


class _CcmCTIDeviceType_Type(Integer32):
    """Custom type ccmCTIDeviceType based on Integer32"""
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
        *(("unknown", 1),
          ("other", 2),
          ("ctiRoutePoint", 3),
          ("ctiPort", 4))
    )


_CcmCTIDeviceType_Type.__name__ = "Integer32"
_CcmCTIDeviceType_Object = MibTableColumn
ccmCTIDeviceType = _CcmCTIDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 3),
    _CcmCTIDeviceType_Type()
)
ccmCTIDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceType.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmCTIDeviceType.setDescription("The type of CTI Device. unknown: Unknown CTI Device other: Unidentified CTI Device ctiRoutePoint: A CTI Route Point ctiPort: A CTI Port.")


class _CcmCTIDeviceDescription_Type(SnmpAdminString):
    """Custom type ccmCTIDeviceDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmCTIDeviceDescription_Type.__name__ = "SnmpAdminString"
_CcmCTIDeviceDescription_Object = MibTableColumn
ccmCTIDeviceDescription = _CcmCTIDeviceDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 4),
    _CcmCTIDeviceDescription_Type()
)
ccmCTIDeviceDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceDescription.setDescription("A description of the CTI Device. This description is given when the CTI Device is configured in the CUCM.")
_CcmCTIDeviceStatus_Type = CcmDeviceStatus
_CcmCTIDeviceStatus_Object = MibTableColumn
ccmCTIDeviceStatus = _CcmCTIDeviceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 5),
    _CcmCTIDeviceStatus_Type()
)
ccmCTIDeviceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceStatus.setDescription("The status of the CTI Device. The CTI Device status changes from unknown to registered when it registers itself with the local CUCM.")
_CcmCTIDevicePoolIndex_Type = CcmIndexOrZero
_CcmCTIDevicePoolIndex_Object = MibTableColumn
ccmCTIDevicePoolIndex = _CcmCTIDevicePoolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 6),
    _CcmCTIDevicePoolIndex_Type()
)
ccmCTIDevicePoolIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDevicePoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDevicePoolIndex.setDescription("A positive value of this index is used to identify the Device Pool to which this CTI Device entry belongs. A value of 0 indicates that the index to the Device Pool table is Unknown.")
_CcmCTIDeviceInetAddressType_Type = InetAddressType
_CcmCTIDeviceInetAddressType_Object = MibTableColumn
ccmCTIDeviceInetAddressType = _CcmCTIDeviceInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 7),
    _CcmCTIDeviceInetAddressType_Type()
)
ccmCTIDeviceInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceInetAddressType.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmCTIDeviceInetAddressType.setDescription("This object identifies the IP address type of the CTIDevice. The value of this object is 'unknown(0)' if the IP address of a CTIDevice is not available.")
_CcmCTIDeviceInetAddress_Type = InetAddress
_CcmCTIDeviceInetAddress_Object = MibTableColumn
ccmCTIDeviceInetAddress = _CcmCTIDeviceInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 8),
    _CcmCTIDeviceInetAddress_Type()
)
ccmCTIDeviceInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceInetAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmCTIDeviceInetAddress.setDescription("This object identifies IP Address of the host where this CTI Device is running. If the IP address is not available then this object contains an empty string. The type of address for this is identified by ccmCTIDeviceInetAddressType.")


class _CcmCTIDeviceAppInfo_Type(SnmpAdminString):
    """Custom type ccmCTIDeviceAppInfo based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CcmCTIDeviceAppInfo_Type.__name__ = "SnmpAdminString"
_CcmCTIDeviceAppInfo_Object = MibTableColumn
ccmCTIDeviceAppInfo = _CcmCTIDeviceAppInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 9),
    _CcmCTIDeviceAppInfo_Type()
)
ccmCTIDeviceAppInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceAppInfo.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmCTIDeviceAppInfo.setDescription("The appinfo string indicates the application name/ type that uses this CTI Device.")
_CcmCTIDeviceStatusReason_Type = CcmDevFailCauseCode
_CcmCTIDeviceStatusReason_Object = MibTableColumn
ccmCTIDeviceStatusReason = _CcmCTIDeviceStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 10),
    _CcmCTIDeviceStatusReason_Type()
)
ccmCTIDeviceStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceStatusReason.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmCTIDeviceStatusReason.setDescription("The reason code associated with the CTI Device status change.")
_CcmCTIDeviceTimeLastStatusUpdt_Type = DateAndTime
_CcmCTIDeviceTimeLastStatusUpdt_Object = MibTableColumn
ccmCTIDeviceTimeLastStatusUpdt = _CcmCTIDeviceTimeLastStatusUpdt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 11),
    _CcmCTIDeviceTimeLastStatusUpdt_Type()
)
ccmCTIDeviceTimeLastStatusUpdt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceTimeLastStatusUpdt.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceTimeLastStatusUpdt.setDescription("The time the status of the CTI device changed.")
_CcmCTIDeviceTimeLastRegistered_Type = DateAndTime
_CcmCTIDeviceTimeLastRegistered_Object = MibTableColumn
ccmCTIDeviceTimeLastRegistered = _CcmCTIDeviceTimeLastRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 12),
    _CcmCTIDeviceTimeLastRegistered_Type()
)
ccmCTIDeviceTimeLastRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceTimeLastRegistered.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceTimeLastRegistered.setDescription("The time the CTI Device last registered with the call manager.")
_CcmCTIDeviceProductTypeIndex_Type = CcmIndexOrZero
_CcmCTIDeviceProductTypeIndex_Object = MibTableColumn
ccmCTIDeviceProductTypeIndex = _CcmCTIDeviceProductTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 13),
    _CcmCTIDeviceProductTypeIndex_Type()
)
ccmCTIDeviceProductTypeIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceProductTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceProductTypeIndex.setDescription("A positive value of this index is used to identify the related product type entry in the ccmProductTypeTable. A value of 0 indicates that the index to the ccmProductTypeTable is Unknown.")
_CcmCTIDeviceInetAddressIPv4_Type = InetAddressIPv4
_CcmCTIDeviceInetAddressIPv4_Object = MibTableColumn
ccmCTIDeviceInetAddressIPv4 = _CcmCTIDeviceInetAddressIPv4_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 14),
    _CcmCTIDeviceInetAddressIPv4_Type()
)
ccmCTIDeviceInetAddressIPv4.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceInetAddressIPv4.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceInetAddressIPv4.setDescription("This object identifies IPv4 Address of the host where this CTI Device is running. If the IPv4 address is not available then this object contains an empty string.")
_CcmCTIDeviceInetAddressIPv6_Type = InetAddressIPv6
_CcmCTIDeviceInetAddressIPv6_Object = MibTableColumn
ccmCTIDeviceInetAddressIPv6 = _CcmCTIDeviceInetAddressIPv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 15),
    _CcmCTIDeviceInetAddressIPv6_Type()
)
ccmCTIDeviceInetAddressIPv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceInetAddressIPv6.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceInetAddressIPv6.setDescription("This object identifies IPv6 Address of the host where this CTI Device is running. If the IPv6 address is not available then this object contains an empty string.")
_CcmCTIDeviceUnregReason_Type = CcmDevUnregCauseCode
_CcmCTIDeviceUnregReason_Object = MibTableColumn
ccmCTIDeviceUnregReason = _CcmCTIDeviceUnregReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 16),
    _CcmCTIDeviceUnregReason_Type()
)
ccmCTIDeviceUnregReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceUnregReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceUnregReason.setDescription("The reason code associated with unregistered CTI Device.")
_CcmCTIDeviceRegFailReason_Type = CcmDevRegFailCauseCode
_CcmCTIDeviceRegFailReason_Object = MibTableColumn
ccmCTIDeviceRegFailReason = _CcmCTIDeviceRegFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 1, 1, 17),
    _CcmCTIDeviceRegFailReason_Type()
)
ccmCTIDeviceRegFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceRegFailReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceRegFailReason.setDescription("The reason code associated with registration failed CTI Device.")
_CcmCTIDeviceDirNumTable_Object = MibTable
ccmCTIDeviceDirNumTable = _CcmCTIDeviceDirNumTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 2)
)
if mibBuilder.loadTexts:
    ccmCTIDeviceDirNumTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceDirNumTable.setDescription("The table containing a list of directory numbers that are assigned to all of the registered and unregistered CTI Devices in the ccmCTIDeviceTable.")
_CcmCTIDeviceDirNumEntry_Object = MibTableRow
ccmCTIDeviceDirNumEntry = _CcmCTIDeviceDirNumEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 2, 1)
)
ccmCTIDeviceDirNumEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmCTIDeviceIndex"),
    (0, "CISCO-CCM-MIB", "ccmCTIDeviceDirNumIndex"),
)
if mibBuilder.loadTexts:
    ccmCTIDeviceDirNumEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceDirNumEntry.setDescription("An entry (conceptual row) in the CTIDeviceDirNum Table, containing the information about a particular CTI Device extension.")
_CcmCTIDeviceDirNumIndex_Type = CcmIndex
_CcmCTIDeviceDirNumIndex_Object = MibTableColumn
ccmCTIDeviceDirNumIndex = _CcmCTIDeviceDirNumIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 2, 1, 1),
    _CcmCTIDeviceDirNumIndex_Type()
)
ccmCTIDeviceDirNumIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmCTIDeviceDirNumIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceDirNumIndex.setDescription("An arbitrary integer, selected by the local system, which identifies a Directory Number of a CTI Device.")


class _CcmCTIDeviceDirNum_Type(SnmpAdminString):
    """Custom type ccmCTIDeviceDirNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 24),
    )


_CcmCTIDeviceDirNum_Type.__name__ = "SnmpAdminString"
_CcmCTIDeviceDirNum_Object = MibTableColumn
ccmCTIDeviceDirNum = _CcmCTIDeviceDirNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 8, 2, 1, 2),
    _CcmCTIDeviceDirNum_Type()
)
ccmCTIDeviceDirNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDeviceDirNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceDirNum.setDescription("A Directory Number of the CTI Device.")
_CcmAlarmConfigInfo_ObjectIdentity = ObjectIdentity
ccmAlarmConfigInfo = _CcmAlarmConfigInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 9)
)


class _CcmCallManagerAlarmEnable_Type(TruthValue):
    """Custom type ccmCallManagerAlarmEnable based on TruthValue"""
    defaultValue = 1


_CcmCallManagerAlarmEnable_Type.__name__ = "TruthValue"
_CcmCallManagerAlarmEnable_Object = MibScalar
ccmCallManagerAlarmEnable = _CcmCallManagerAlarmEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 9, 1),
    _CcmCallManagerAlarmEnable_Type()
)
ccmCallManagerAlarmEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmCallManagerAlarmEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallManagerAlarmEnable.setDescription("Allows the generation of Alarms in response to CallManager general failures. true(1): Enabling this object will allow the CUCM agent to generate the following alarms - ccmCallManagerFailure, ccmMediaResourceListExhausted, ccmRouteListExhausted and ccmTLSConnectionFailure. This is the default value. false(2): Disabling this object will stop the generation of the following alarms by the CUCM agent - ccmCallManagerFailure ccmMediaResourceListExhausted, ccmRouteListExhausted and ccmTLSConnectionFailure.")


class _CcmPhoneFailedAlarmInterval_Type(Integer32):
    """Custom type ccmPhoneFailedAlarmInterval based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(30, 3600),
    )


_CcmPhoneFailedAlarmInterval_Type.__name__ = "Integer32"
_CcmPhoneFailedAlarmInterval_Object = MibScalar
ccmPhoneFailedAlarmInterval = _CcmPhoneFailedAlarmInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 9, 2),
    _CcmPhoneFailedAlarmInterval_Type()
)
ccmPhoneFailedAlarmInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPhoneFailedAlarmInterval.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedAlarmInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmPhoneFailedAlarmInterval.setDescription("The minimum interval between sending of the ccmPhoneFailed notification in seconds. The ccmPhoneFailed notification is only sent when there is at least one entry in the ccmPhoneFailedTable and the notification has not been sent for the last ccmPhoneFailedAlarmInterval defined in this object. A value of 0 indicates that the alarm notification is disabled.")


class _CcmPhoneFailedStorePeriod_Type(Integer32):
    """Custom type ccmPhoneFailedStorePeriod based on Integer32"""
    defaultValue = 1800

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1800, 3600),
    )


_CcmPhoneFailedStorePeriod_Type.__name__ = "Integer32"
_CcmPhoneFailedStorePeriod_Object = MibScalar
ccmPhoneFailedStorePeriod = _CcmPhoneFailedStorePeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 9, 3),
    _CcmPhoneFailedStorePeriod_Type()
)
ccmPhoneFailedStorePeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPhoneFailedStorePeriod.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailedStorePeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmPhoneFailedStorePeriod.setDescription("The time duration for storing each entry in the ccmPhoneFailedTable. The entries which have not been updated and kept at least this period will be deleted. This value should ideally be set to a higher value than the ccmPhoneFailedAlarmInterval object.")


class _CcmPhoneStatusUpdateAlarmInterv_Type(Integer32):
    """Custom type ccmPhoneStatusUpdateAlarmInterv based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(30, 3600),
    )


_CcmPhoneStatusUpdateAlarmInterv_Type.__name__ = "Integer32"
_CcmPhoneStatusUpdateAlarmInterv_Object = MibScalar
ccmPhoneStatusUpdateAlarmInterv = _CcmPhoneStatusUpdateAlarmInterv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 9, 4),
    _CcmPhoneStatusUpdateAlarmInterv_Type()
)
ccmPhoneStatusUpdateAlarmInterv.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateAlarmInterv.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateAlarmInterv.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateAlarmInterv.setDescription("The minimum interval between sending of the ccmPhoneStatusUpdate notification in seconds. The ccmPhoneStatusUpdate notification is only sent when there is at least one entry in the ccmPhoneStatusUpdateTable and the notification has not been sent for the last ccmPhoneStatusUpdateAlarmInterv defined in this object. A value of 0 indicates that the alarm notification is disabled.")


class _CcmPhoneStatusUpdateStorePeriod_Type(Integer32):
    """Custom type ccmPhoneStatusUpdateStorePeriod based on Integer32"""
    defaultValue = 1800

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1800, 3600),
    )


_CcmPhoneStatusUpdateStorePeriod_Type.__name__ = "Integer32"
_CcmPhoneStatusUpdateStorePeriod_Object = MibScalar
ccmPhoneStatusUpdateStorePeriod = _CcmPhoneStatusUpdateStorePeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 9, 5),
    _CcmPhoneStatusUpdateStorePeriod_Type()
)
ccmPhoneStatusUpdateStorePeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateStorePeriod.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateStorePeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdateStorePeriod.setDescription("The time duration for storing each entry in the ccmPhoneStatusUpdateTable. The entries which have been kept at least this period will be deleted. This value should ideally be set to a higher value than the ccmPhoneStatusUpdateAlarmInterv object.")


class _CcmGatewayAlarmEnable_Type(TruthValue):
    """Custom type ccmGatewayAlarmEnable based on TruthValue"""
    defaultValue = 1


_CcmGatewayAlarmEnable_Type.__name__ = "TruthValue"
_CcmGatewayAlarmEnable_Object = MibScalar
ccmGatewayAlarmEnable = _CcmGatewayAlarmEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 9, 6),
    _CcmGatewayAlarmEnable_Type()
)
ccmGatewayAlarmEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmGatewayAlarmEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayAlarmEnable.setDescription("Allows the generation of Alarms in response to Gateway general failures that the CallManager is aware of. true(1): Enabling this object will allow the CUCM agent to generate the following alarms - ccmGatewayFailedReason and ccmGatewayLayer2Change notifications. This is the default value. false(2): Disabling this object will stop the generation of the following alarms by the CUCM agent - ccmGatewayFailedReason and ccmGatewayLayer2Change.")


class _CcmMaliciousCallAlarmEnable_Type(TruthValue):
    """Custom type ccmMaliciousCallAlarmEnable based on TruthValue"""
    defaultValue = 1


_CcmMaliciousCallAlarmEnable_Type.__name__ = "TruthValue"
_CcmMaliciousCallAlarmEnable_Object = MibScalar
ccmMaliciousCallAlarmEnable = _CcmMaliciousCallAlarmEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 9, 7),
    _CcmMaliciousCallAlarmEnable_Type()
)
ccmMaliciousCallAlarmEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmMaliciousCallAlarmEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmMaliciousCallAlarmEnable.setDescription("Allows the generation of alarms for malicious calls that the local call manager is aware of. true(1): Enabling this object will allow the CUCM agent to generate the ccmMaliciousCall alarm. This is the default value. false(2): Disabling this object will stop the generation of the ccmMaliciousCall alarm.")
_CcmNotificationsInfo_ObjectIdentity = ObjectIdentity
ccmNotificationsInfo = _CcmNotificationsInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10)
)


class _CcmAlarmSeverity_Type(Integer32):
    """Custom type ccmAlarmSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("emergency", 1),
          ("alert", 2),
          ("critical", 3),
          ("error", 4),
          ("warning", 5),
          ("notice", 6),
          ("informational", 7))
    )


_CcmAlarmSeverity_Type.__name__ = "Integer32"
_CcmAlarmSeverity_Object = MibScalar
ccmAlarmSeverity = _CcmAlarmSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 1),
    _CcmAlarmSeverity_Type()
)
ccmAlarmSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmAlarmSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ccmAlarmSeverity.setDescription("The Alarm Severity code. emergency: System unusable alert: Immediate response needed critical: Critical condition error: Error condition warning: Warning condition notice: Normal but significant condition informational: Informational situation.")


class _CcmFailCauseCode_Type(Integer32):
    """Custom type ccmFailCauseCode based on Integer32"""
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
              12)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("heartBeatStopped", 2),
          ("routerThreadDied", 3),
          ("timerThreadDied", 4),
          ("criticalThreadDied", 5),
          ("deviceMgrInitFailed", 6),
          ("digitAnalysisInitFailed", 7),
          ("callControlInitFailed", 8),
          ("linkMgrInitFailed", 9),
          ("dbMgrInitFailed", 10),
          ("msgTranslatorInitFailed", 11),
          ("suppServicesInitFailed", 12))
    )


_CcmFailCauseCode_Type.__name__ = "Integer32"
_CcmFailCauseCode_Object = MibScalar
ccmFailCauseCode = _CcmFailCauseCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 2),
    _CcmFailCauseCode_Type()
)
ccmFailCauseCode.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmFailCauseCode.setStatus("current")
if mibBuilder.loadTexts:
    ccmFailCauseCode.setDescription("The Cause code of the failure. This cause is derived from a monitoring thread in the CallManager or from a heartbeat monitoring process. unknown: Unknown heartBeatStopped: The CallManager stops generating a heartbeat routerThreadDied: The CallManager detects the death of the router thread timerThreadDied: The CallManager detects the death of the timer thread criticalThreadDied: The CallManager detects the death of one of its critical threads deviceMgrInitFailed: The CallManager fails to start its device manager subsystem digitAnalysisInitFailed: The CallManager fails to start its digit analysis subsystem callControlInitFailed: The CallManager fails to start its call control subsystem linkMgrInitFailed: The CallManager fails to start its link manager subsystem dbMgrInitFailed: The CallManager fails to start its database manager subsystem msgTranslatorInitFailed: The CallManager fails to start its message translation manager subsystem suppServicesInitFailed: The CallManager fails to start its supplementary services subsystem.")
_CcmPhoneFailures_Type = Unsigned32
_CcmPhoneFailures_Object = MibScalar
ccmPhoneFailures = _CcmPhoneFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 3),
    _CcmPhoneFailures_Type()
)
ccmPhoneFailures.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmPhoneFailures.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneFailures.setDescription("The count of the phone initialization or communication failures that are stored in the ccmPhoneFailedTable object.")
_CcmPhoneUpdates_Type = Unsigned32
_CcmPhoneUpdates_Object = MibScalar
ccmPhoneUpdates = _CcmPhoneUpdates_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 4),
    _CcmPhoneUpdates_Type()
)
ccmPhoneUpdates.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmPhoneUpdates.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneUpdates.setDescription("The count of the phone status changes that are stored in the ccmPhoneStatusUpdateTable object.")
_CcmGatewayFailCauseCode_Type = CcmDevFailCauseCode
_CcmGatewayFailCauseCode_Object = MibScalar
ccmGatewayFailCauseCode = _CcmGatewayFailCauseCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 5),
    _CcmGatewayFailCauseCode_Type()
)
ccmGatewayFailCauseCode.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmGatewayFailCauseCode.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmGatewayFailCauseCode.setDescription("States the reason for a gateway device communication error.")


class _CcmMediaResourceType_Type(Integer32):
    """Custom type ccmMediaResourceType based on Integer32"""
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
        *(("unknown", 1),
          ("mediaTerminationPoint", 2),
          ("transcoder", 3),
          ("conferenceBridge", 4),
          ("musicOnHold", 5))
    )


_CcmMediaResourceType_Type.__name__ = "Integer32"
_CcmMediaResourceType_Object = MibScalar
ccmMediaResourceType = _CcmMediaResourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 6),
    _CcmMediaResourceType_Type()
)
ccmMediaResourceType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmMediaResourceType.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaResourceType.setDescription("The type of media resource. unknown: Unknown resource type mediaTerminationPoint: Media Termination Point transcoder: Transcoder conferenceBridge: Conference Bridge musicOnHold: Music On Hold.")


class _CcmMediaResourceListName_Type(SnmpAdminString):
    """Custom type ccmMediaResourceListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmMediaResourceListName_Type.__name__ = "SnmpAdminString"
_CcmMediaResourceListName_Object = MibScalar
ccmMediaResourceListName = _CcmMediaResourceListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 7),
    _CcmMediaResourceListName_Type()
)
ccmMediaResourceListName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmMediaResourceListName.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaResourceListName.setDescription("The name of a Media Resource List. This name is assigned when a new Media Resource List is added to the CallManager.")


class _CcmRouteListName_Type(SnmpAdminString):
    """Custom type ccmRouteListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmRouteListName_Type.__name__ = "SnmpAdminString"
_CcmRouteListName_Object = MibScalar
ccmRouteListName = _CcmRouteListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 8),
    _CcmRouteListName_Type()
)
ccmRouteListName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmRouteListName.setStatus("current")
if mibBuilder.loadTexts:
    ccmRouteListName.setDescription("The name of a Route List. This name is assigned when a new Route List is added to the CallManager.")


class _CcmGatewayPhysIfIndex_Type(Integer32):
    """Custom type ccmGatewayPhysIfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CcmGatewayPhysIfIndex_Type.__name__ = "Integer32"
_CcmGatewayPhysIfIndex_Object = MibScalar
ccmGatewayPhysIfIndex = _CcmGatewayPhysIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 9),
    _CcmGatewayPhysIfIndex_Type()
)
ccmGatewayPhysIfIndex.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmGatewayPhysIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayPhysIfIndex.setDescription("This object is the identifier of an interface in a gateway that has registered with the local CallManager. On a DS1/E1 interface, this should be the same as the ifIndex value in the gateway.")


class _CcmGatewayPhysIfL2Status_Type(Integer32):
    """Custom type ccmGatewayPhysIfL2Status based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("up", 2),
          ("down", 3))
    )


_CcmGatewayPhysIfL2Status_Type.__name__ = "Integer32"
_CcmGatewayPhysIfL2Status_Object = MibScalar
ccmGatewayPhysIfL2Status = _CcmGatewayPhysIfL2Status_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 10),
    _CcmGatewayPhysIfL2Status_Type()
)
ccmGatewayPhysIfL2Status.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmGatewayPhysIfL2Status.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayPhysIfL2Status.setDescription("The layer 2 status of a physical interface in a gateway that has registered with the local CallManager. unknown: Unknown status up: Interface is up down: Interface is down.")


class _CcmMaliCallCalledPartyName_Type(SnmpAdminString):
    """Custom type ccmMaliCallCalledPartyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmMaliCallCalledPartyName_Type.__name__ = "SnmpAdminString"
_CcmMaliCallCalledPartyName_Object = MibScalar
ccmMaliCallCalledPartyName = _CcmMaliCallCalledPartyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 11),
    _CcmMaliCallCalledPartyName_Type()
)
ccmMaliCallCalledPartyName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmMaliCallCalledPartyName.setStatus("current")
if mibBuilder.loadTexts:
    ccmMaliCallCalledPartyName.setDescription("The display name of the called party who received the malicious call.")


class _CcmMaliCallCalledPartyNumber_Type(SnmpAdminString):
    """Custom type ccmMaliCallCalledPartyNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmMaliCallCalledPartyNumber_Type.__name__ = "SnmpAdminString"
_CcmMaliCallCalledPartyNumber_Object = MibScalar
ccmMaliCallCalledPartyNumber = _CcmMaliCallCalledPartyNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 12),
    _CcmMaliCallCalledPartyNumber_Type()
)
ccmMaliCallCalledPartyNumber.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmMaliCallCalledPartyNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmMaliCallCalledPartyNumber.setDescription("The phone number of the device where the malicious call is received.")


class _CcmMaliCallCalledDeviceName_Type(SnmpAdminString):
    """Custom type ccmMaliCallCalledDeviceName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmMaliCallCalledDeviceName_Type.__name__ = "SnmpAdminString"
_CcmMaliCallCalledDeviceName_Object = MibScalar
ccmMaliCallCalledDeviceName = _CcmMaliCallCalledDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 13),
    _CcmMaliCallCalledDeviceName_Type()
)
ccmMaliCallCalledDeviceName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmMaliCallCalledDeviceName.setStatus("current")
if mibBuilder.loadTexts:
    ccmMaliCallCalledDeviceName.setDescription("The name of the device where the malicious call is received.")


class _CcmMaliCallCallingPartyName_Type(SnmpAdminString):
    """Custom type ccmMaliCallCallingPartyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmMaliCallCallingPartyName_Type.__name__ = "SnmpAdminString"
_CcmMaliCallCallingPartyName_Object = MibScalar
ccmMaliCallCallingPartyName = _CcmMaliCallCallingPartyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 14),
    _CcmMaliCallCallingPartyName_Type()
)
ccmMaliCallCallingPartyName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmMaliCallCallingPartyName.setStatus("current")
if mibBuilder.loadTexts:
    ccmMaliCallCallingPartyName.setDescription("The display name of the caller whose call is registered as malicious with the local call manager.")


class _CcmMaliCallCallingPartyNumber_Type(SnmpAdminString):
    """Custom type ccmMaliCallCallingPartyNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmMaliCallCallingPartyNumber_Type.__name__ = "SnmpAdminString"
_CcmMaliCallCallingPartyNumber_Object = MibScalar
ccmMaliCallCallingPartyNumber = _CcmMaliCallCallingPartyNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 15),
    _CcmMaliCallCallingPartyNumber_Type()
)
ccmMaliCallCallingPartyNumber.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmMaliCallCallingPartyNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmMaliCallCallingPartyNumber.setDescription("The phone number of the caller whose call is registered as malicious with the local call manager.")


class _CcmMaliCallCallingDeviceName_Type(SnmpAdminString):
    """Custom type ccmMaliCallCallingDeviceName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmMaliCallCallingDeviceName_Type.__name__ = "SnmpAdminString"
_CcmMaliCallCallingDeviceName_Object = MibScalar
ccmMaliCallCallingDeviceName = _CcmMaliCallCallingDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 16),
    _CcmMaliCallCallingDeviceName_Type()
)
ccmMaliCallCallingDeviceName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmMaliCallCallingDeviceName.setStatus("current")
if mibBuilder.loadTexts:
    ccmMaliCallCallingDeviceName.setDescription("The edge device name through which the malicious call originated or passed through.")
_CcmMaliCallTime_Type = DateAndTime
_CcmMaliCallTime_Object = MibScalar
ccmMaliCallTime = _CcmMaliCallTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 17),
    _CcmMaliCallTime_Type()
)
ccmMaliCallTime.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmMaliCallTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmMaliCallTime.setDescription("The time when the malicious call is detected by the local call manager.")


class _CcmQualityRprtSourceDevName_Type(SnmpAdminString):
    """Custom type ccmQualityRprtSourceDevName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmQualityRprtSourceDevName_Type.__name__ = "SnmpAdminString"
_CcmQualityRprtSourceDevName_Object = MibScalar
ccmQualityRprtSourceDevName = _CcmQualityRprtSourceDevName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 18),
    _CcmQualityRprtSourceDevName_Type()
)
ccmQualityRprtSourceDevName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmQualityRprtSourceDevName.setStatus("current")
if mibBuilder.loadTexts:
    ccmQualityRprtSourceDevName.setDescription("The name of the source device from where the problem was reported.")


class _CcmQualityRprtClusterId_Type(SnmpAdminString):
    """Custom type ccmQualityRprtClusterId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmQualityRprtClusterId_Type.__name__ = "SnmpAdminString"
_CcmQualityRprtClusterId_Object = MibScalar
ccmQualityRprtClusterId = _CcmQualityRprtClusterId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 19),
    _CcmQualityRprtClusterId_Type()
)
ccmQualityRprtClusterId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmQualityRprtClusterId.setStatus("current")
if mibBuilder.loadTexts:
    ccmQualityRprtClusterId.setDescription("The cluster identifier of the source device.")


class _CcmQualityRprtCategory_Type(SnmpAdminString):
    """Custom type ccmQualityRprtCategory based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmQualityRprtCategory_Type.__name__ = "SnmpAdminString"
_CcmQualityRprtCategory_Object = MibScalar
ccmQualityRprtCategory = _CcmQualityRprtCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 20),
    _CcmQualityRprtCategory_Type()
)
ccmQualityRprtCategory.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmQualityRprtCategory.setStatus("current")
if mibBuilder.loadTexts:
    ccmQualityRprtCategory.setDescription("The category of the problem reported.")


class _CcmQualityRprtReasonCode_Type(SnmpAdminString):
    """Custom type ccmQualityRprtReasonCode based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmQualityRprtReasonCode_Type.__name__ = "SnmpAdminString"
_CcmQualityRprtReasonCode_Object = MibScalar
ccmQualityRprtReasonCode = _CcmQualityRprtReasonCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 21),
    _CcmQualityRprtReasonCode_Type()
)
ccmQualityRprtReasonCode.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmQualityRprtReasonCode.setStatus("current")
if mibBuilder.loadTexts:
    ccmQualityRprtReasonCode.setDescription("The description of the problem reported.")
_CcmQualityRprtTime_Type = DateAndTime
_CcmQualityRprtTime_Object = MibScalar
ccmQualityRprtTime = _CcmQualityRprtTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 22),
    _CcmQualityRprtTime_Type()
)
ccmQualityRprtTime.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmQualityRprtTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmQualityRprtTime.setDescription("The time when the problem was reported.")


class _CcmTLSDevName_Type(SnmpAdminString):
    """Custom type ccmTLSDevName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmTLSDevName_Type.__name__ = "SnmpAdminString"
_CcmTLSDevName_Object = MibScalar
ccmTLSDevName = _CcmTLSDevName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 23),
    _CcmTLSDevName_Type()
)
ccmTLSDevName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmTLSDevName.setStatus("current")
if mibBuilder.loadTexts:
    ccmTLSDevName.setDescription("The device for which TLS connection failure was reported.")
_CcmTLSDevInetAddressType_Type = InetAddressType
_CcmTLSDevInetAddressType_Object = MibScalar
ccmTLSDevInetAddressType = _CcmTLSDevInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 24),
    _CcmTLSDevInetAddressType_Type()
)
ccmTLSDevInetAddressType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmTLSDevInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmTLSDevInetAddressType.setDescription("This object identifies the type of address for the device for which TLS connection failure was reported.")
_CcmTLSDevInetAddress_Type = InetAddress
_CcmTLSDevInetAddress_Object = MibScalar
ccmTLSDevInetAddress = _CcmTLSDevInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 25),
    _CcmTLSDevInetAddress_Type()
)
ccmTLSDevInetAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmTLSDevInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmTLSDevInetAddress.setDescription("This object identifies IP Address of the device, for which TLS connection failure was reported. The type of address for this is identified by ccmTLSDevInetAddressType.")
_CcmTLSConnFailTime_Type = DateAndTime
_CcmTLSConnFailTime_Object = MibScalar
ccmTLSConnFailTime = _CcmTLSConnFailTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 26),
    _CcmTLSConnFailTime_Type()
)
ccmTLSConnFailTime.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmTLSConnFailTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmTLSConnFailTime.setDescription("The time when TLS connection failure was detected by the local call manager.")


class _CcmTLSConnectionFailReasonCode_Type(Integer32):
    """Custom type ccmTLSConnectionFailReasonCode based on Integer32"""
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
        *(("unknown", 1),
          ("authenticationerror", 2),
          ("invalidx509nameincertificate", 3),
          ("invalidtlscipher", 4))
    )


_CcmTLSConnectionFailReasonCode_Type.__name__ = "Integer32"
_CcmTLSConnectionFailReasonCode_Object = MibScalar
ccmTLSConnectionFailReasonCode = _CcmTLSConnectionFailReasonCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 27),
    _CcmTLSConnectionFailReasonCode_Type()
)
ccmTLSConnectionFailReasonCode.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmTLSConnectionFailReasonCode.setStatus("current")
if mibBuilder.loadTexts:
    ccmTLSConnectionFailReasonCode.setDescription("The reason for connection failure.")
_CcmGatewayRegFailCauseCode_Type = CcmDevRegFailCauseCode
_CcmGatewayRegFailCauseCode_Object = MibScalar
ccmGatewayRegFailCauseCode = _CcmGatewayRegFailCauseCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 10, 28),
    _CcmGatewayRegFailCauseCode_Type()
)
ccmGatewayRegFailCauseCode.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmGatewayRegFailCauseCode.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayRegFailCauseCode.setDescription("States the reason for a gateway device registration failure.")
_CcmH323DeviceInfo_ObjectIdentity = ObjectIdentity
ccmH323DeviceInfo = _CcmH323DeviceInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11)
)
_CcmH323DeviceTable_Object = MibTable
ccmH323DeviceTable = _CcmH323DeviceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1)
)
if mibBuilder.loadTexts:
    ccmH323DeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DeviceTable.setDescription("The table containing a list of all H323 devices in the CUCM cluster which the local CUCM is aware of. When the local CUCM is restarted, this table will be refreshed.")
_CcmH323DeviceEntry_Object = MibTableRow
ccmH323DeviceEntry = _CcmH323DeviceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1)
)
ccmH323DeviceEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmH323DevIndex"),
)
if mibBuilder.loadTexts:
    ccmH323DeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DeviceEntry.setDescription("An entry (conceptual row) in the H323Device Table, containing the information about a particular H323 Device.")
_CcmH323DevIndex_Type = CcmIndex
_CcmH323DevIndex_Object = MibTableColumn
ccmH323DevIndex = _CcmH323DevIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 1),
    _CcmH323DevIndex_Type()
)
ccmH323DevIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmH323DevIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevIndex.setDescription("An arbitrary integer, selected by the local CUCM, which identifies a H323 Device entry in the table.")


class _CcmH323DevName_Type(SnmpAdminString):
    """Custom type ccmH323DevName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmH323DevName_Type.__name__ = "SnmpAdminString"
_CcmH323DevName_Object = MibTableColumn
ccmH323DevName = _CcmH323DevName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 2),
    _CcmH323DevName_Type()
)
ccmH323DevName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevName.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevName.setDescription("The device name assigned to the H323 Device. This name is assigned when a new H323 device is added to the CallManager.")
_CcmH323DevProductId_Type = CcmDeviceProductId
_CcmH323DevProductId_Object = MibTableColumn
ccmH323DevProductId = _CcmH323DevProductId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 3),
    _CcmH323DevProductId_Type()
)
ccmH323DevProductId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevProductId.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmH323DevProductId.setDescription("The product identifier of the H323 device.")


class _CcmH323DevDescription_Type(SnmpAdminString):
    """Custom type ccmH323DevDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcmH323DevDescription_Type.__name__ = "SnmpAdminString"
_CcmH323DevDescription_Object = MibTableColumn
ccmH323DevDescription = _CcmH323DevDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 4),
    _CcmH323DevDescription_Type()
)
ccmH323DevDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevDescription.setDescription("A description of the H323 device. This description is given when the H323 device is configured in the CUCM.")
_CcmH323DevInetAddressType_Type = InetAddressType
_CcmH323DevInetAddressType_Object = MibTableColumn
ccmH323DevInetAddressType = _CcmH323DevInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 5),
    _CcmH323DevInetAddressType_Type()
)
ccmH323DevInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevInetAddressType.setDescription("This object identifies the IP address type of the H323 device. The value of this object is 'unknown(0)' if the IP address of a H323 device is not available.")
_CcmH323DevInetAddress_Type = InetAddress
_CcmH323DevInetAddress_Object = MibTableColumn
ccmH323DevInetAddress = _CcmH323DevInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 6),
    _CcmH323DevInetAddress_Type()
)
ccmH323DevInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevInetAddress.setDescription("This object identifies last known IP Address of the H323 device. If the IP address is not available then this object contains an empty string. The type of address for this is identified by ccmH323DevInetAddressType.")
_CcmH323DevCnfgGKInetAddressType_Type = InetAddressType
_CcmH323DevCnfgGKInetAddressType_Object = MibTableColumn
ccmH323DevCnfgGKInetAddressType = _CcmH323DevCnfgGKInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 7),
    _CcmH323DevCnfgGKInetAddressType_Type()
)
ccmH323DevCnfgGKInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevCnfgGKInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevCnfgGKInetAddressType.setDescription("This object identifies the IP address type of the gatekeeper device. The value of this object is 'unknown(0)' if the IP address of a H323 gatekeeper is not available.")
_CcmH323DevCnfgGKInetAddress_Type = InetAddress
_CcmH323DevCnfgGKInetAddress_Object = MibTableColumn
ccmH323DevCnfgGKInetAddress = _CcmH323DevCnfgGKInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 8),
    _CcmH323DevCnfgGKInetAddress_Type()
)
ccmH323DevCnfgGKInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevCnfgGKInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevCnfgGKInetAddress.setDescription("This object represents configured gatekeeper DNS name or IP address for this H323 device. This is applicable only for H323 devices with gatekeepers configured. When there is no H323 gatekeeper configured, this object contains an empty string. The type of address for this is identified by ccmH323DevCnfgGKInetAddressType.")
_CcmH323DevAltGK1InetAddressType_Type = InetAddressType
_CcmH323DevAltGK1InetAddressType_Object = MibTableColumn
ccmH323DevAltGK1InetAddressType = _CcmH323DevAltGK1InetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 9),
    _CcmH323DevAltGK1InetAddressType_Type()
)
ccmH323DevAltGK1InetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevAltGK1InetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevAltGK1InetAddressType.setDescription("This object identifies the IP address type of the first alternate gatekeeper. The value of this object is 'unknown(0)' if the IP address of a H323 gatekeeper is not available.")
_CcmH323DevAltGK1InetAddress_Type = InetAddress
_CcmH323DevAltGK1InetAddress_Object = MibTableColumn
ccmH323DevAltGK1InetAddress = _CcmH323DevAltGK1InetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 10),
    _CcmH323DevAltGK1InetAddress_Type()
)
ccmH323DevAltGK1InetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevAltGK1InetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevAltGK1InetAddress.setDescription("This object identifies the first alternate gatekeeper DNS name or IP address for this H323 device. This is applicable only for H323 devices with gatekeepers configured. When there is no first alternate H323 gatekeeper, this object contains an empty string. The type of address for this is identified by ccmH323DevAltGK1InetAddressType.")
_CcmH323DevAltGK2InetAddressType_Type = InetAddressType
_CcmH323DevAltGK2InetAddressType_Object = MibTableColumn
ccmH323DevAltGK2InetAddressType = _CcmH323DevAltGK2InetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 11),
    _CcmH323DevAltGK2InetAddressType_Type()
)
ccmH323DevAltGK2InetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevAltGK2InetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevAltGK2InetAddressType.setDescription("This object identifies the IP address type of the second alternate gatekeeper. The value of this object is 'unknown(0)' if the IP address of a H323 gatekeeper is not available.")
_CcmH323DevAltGK2InetAddress_Type = InetAddress
_CcmH323DevAltGK2InetAddress_Object = MibTableColumn
ccmH323DevAltGK2InetAddress = _CcmH323DevAltGK2InetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 12),
    _CcmH323DevAltGK2InetAddress_Type()
)
ccmH323DevAltGK2InetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevAltGK2InetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevAltGK2InetAddress.setDescription("This object identifies the second alternate gatekeeper DNS name or IP address for this H323 device. This is applicable only for H323 devices with gatekeepers configured. When there is no second alternate H323 gatekeeper, this object contains an empty string. The type of address for this is identified by ccmH323DevAltGK2InetAddressType.")
_CcmH323DevAltGK3InetAddressType_Type = InetAddressType
_CcmH323DevAltGK3InetAddressType_Object = MibTableColumn
ccmH323DevAltGK3InetAddressType = _CcmH323DevAltGK3InetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 13),
    _CcmH323DevAltGK3InetAddressType_Type()
)
ccmH323DevAltGK3InetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevAltGK3InetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevAltGK3InetAddressType.setDescription("This object identifies the IP address type of the third alternate gatekeeper. The value of this object is 'unknown(0)' if the IP address of a H323 gatekeeper is not available.")
_CcmH323DevAltGK3InetAddress_Type = InetAddress
_CcmH323DevAltGK3InetAddress_Object = MibTableColumn
ccmH323DevAltGK3InetAddress = _CcmH323DevAltGK3InetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 14),
    _CcmH323DevAltGK3InetAddress_Type()
)
ccmH323DevAltGK3InetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevAltGK3InetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevAltGK3InetAddress.setDescription("This object identifies the third alternate gatekeeper DNS name or IP address for this H323 device. This is applicable only for H323 devices with gatekeepers configured. When there is no third alternate H323 gatekeeper, this object contains an empty string. The type of address for this is identified by ccmH323DevAltGK3InetAddressType.")
_CcmH323DevAltGK4InetAddressType_Type = InetAddressType
_CcmH323DevAltGK4InetAddressType_Object = MibTableColumn
ccmH323DevAltGK4InetAddressType = _CcmH323DevAltGK4InetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 15),
    _CcmH323DevAltGK4InetAddressType_Type()
)
ccmH323DevAltGK4InetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevAltGK4InetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevAltGK4InetAddressType.setDescription("This object identifies the IP address type of the fourth alternate gatekeeper. The value of this object is 'unknown(0)' if the IP address of a H323 gatekeeper is not available.")
_CcmH323DevAltGK4InetAddress_Type = InetAddress
_CcmH323DevAltGK4InetAddress_Object = MibTableColumn
ccmH323DevAltGK4InetAddress = _CcmH323DevAltGK4InetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 16),
    _CcmH323DevAltGK4InetAddress_Type()
)
ccmH323DevAltGK4InetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevAltGK4InetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevAltGK4InetAddress.setDescription("This object identifies the fourth alternate gatekeeper DNS name or IP address for this H323 device. This is applicable only for H323 devices with gatekeepers configured. When there is no fourth H323 alternate gatekeeper, this object contains an empty string. The type of address for this is identified by ccmH323DevAltGK4InetAddressType.")
_CcmH323DevAltGK5InetAddressType_Type = InetAddressType
_CcmH323DevAltGK5InetAddressType_Object = MibTableColumn
ccmH323DevAltGK5InetAddressType = _CcmH323DevAltGK5InetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 17),
    _CcmH323DevAltGK5InetAddressType_Type()
)
ccmH323DevAltGK5InetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevAltGK5InetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevAltGK5InetAddressType.setDescription("This object identifies the IP address type of the fifth alternate gatekeeper. The value of this object is 'unknown(0)' if the IP address of a H323 gatekeeper is not available.")
_CcmH323DevAltGK5InetAddress_Type = InetAddress
_CcmH323DevAltGK5InetAddress_Object = MibTableColumn
ccmH323DevAltGK5InetAddress = _CcmH323DevAltGK5InetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 18),
    _CcmH323DevAltGK5InetAddress_Type()
)
ccmH323DevAltGK5InetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevAltGK5InetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevAltGK5InetAddress.setDescription("This object identifies the fifth alternate gatekeeper DNS name or IP address for this H323 device. This is applicable only for H323 devices with gatekeepers configured. When there is no fifth H323 alternate gatekeeper, this object contains an empty string. The type of address for this is identified by ccmH323DevAltGK5InetAddressType.")
_CcmH323DevActGKInetAddressType_Type = InetAddressType
_CcmH323DevActGKInetAddressType_Object = MibTableColumn
ccmH323DevActGKInetAddressType = _CcmH323DevActGKInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 19),
    _CcmH323DevActGKInetAddressType_Type()
)
ccmH323DevActGKInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevActGKInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevActGKInetAddressType.setDescription("This object identifies the IP address type of the active gatekeeper. The value of this object is 'unknown(0)' if the IP address of a gatekeeper is not available.")
_CcmH323DevActGKInetAddress_Type = InetAddress
_CcmH323DevActGKInetAddress_Object = MibTableColumn
ccmH323DevActGKInetAddress = _CcmH323DevActGKInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 20),
    _CcmH323DevActGKInetAddress_Type()
)
ccmH323DevActGKInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevActGKInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevActGKInetAddress.setDescription("This object identifies the active alternate gatekeeper DNS name or IP address for this H323 device. This is applicable only for H323 devices with gatekeepers configured. When there is no active alternate H323 gatekeeper, this object contains an empty string. The type of address for this is identified by ccmH323DevActGKInetAddressType.")


class _CcmH323DevStatus_Type(Integer32):
    """Custom type ccmH323DevStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 0),
          ("unknown", 1),
          ("registered", 2),
          ("unregistered", 3),
          ("rejected", 4))
    )


_CcmH323DevStatus_Type.__name__ = "Integer32"
_CcmH323DevStatus_Object = MibTableColumn
ccmH323DevStatus = _CcmH323DevStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 21),
    _CcmH323DevStatus_Type()
)
ccmH323DevStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevStatus.setDescription("The H323 device registration status with the gatekeeper. The status changes from unknown to registered when the H323 device successfully registers itself with the gatekeeper. notApplicable: The registration status is not applicable for this H323 device unknown: The registration status of the H323 device with the gatekeeper is unknown registered: The H323 device has registered with the gatekeeper successfully unregistered: The H323 device is no longer registered with the gatekeeper rejected: Registration request from the H323 device was rejected by the gatekeeper.")
_CcmH323DevStatusReason_Type = CcmDevFailCauseCode
_CcmH323DevStatusReason_Object = MibTableColumn
ccmH323DevStatusReason = _CcmH323DevStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 22),
    _CcmH323DevStatusReason_Type()
)
ccmH323DevStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevStatusReason.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmH323DevStatusReason.setDescription("The reason code associated with ccmH233DevStatus change. This is applicable only for H323 devices with gatekeepers configured.")
_CcmH323DevTimeLastStatusUpdt_Type = DateAndTime
_CcmH323DevTimeLastStatusUpdt_Object = MibTableColumn
ccmH323DevTimeLastStatusUpdt = _CcmH323DevTimeLastStatusUpdt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 23),
    _CcmH323DevTimeLastStatusUpdt_Type()
)
ccmH323DevTimeLastStatusUpdt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevTimeLastStatusUpdt.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevTimeLastStatusUpdt.setDescription("The time the registration status with the gatekeeper changed. This is applicable only for H323 devices with gatekeepers configured.")
_CcmH323DevTimeLastRegistered_Type = DateAndTime
_CcmH323DevTimeLastRegistered_Object = MibTableColumn
ccmH323DevTimeLastRegistered = _CcmH323DevTimeLastRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 24),
    _CcmH323DevTimeLastRegistered_Type()
)
ccmH323DevTimeLastRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevTimeLastRegistered.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevTimeLastRegistered.setDescription("The time when the H323 device last registered with the gatekeeper. This is applicable only for H323 devices with gatekeepers configured.")
_CcmH323DevRmtCM1InetAddressType_Type = InetAddressType
_CcmH323DevRmtCM1InetAddressType_Object = MibTableColumn
ccmH323DevRmtCM1InetAddressType = _CcmH323DevRmtCM1InetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 25),
    _CcmH323DevRmtCM1InetAddressType_Type()
)
ccmH323DevRmtCM1InetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM1InetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM1InetAddressType.setDescription("This object identifies the IP address type of the first remote call manager. The value of this object is 'unknown(0)' if the first remote call manager is not configured.")
_CcmH323DevRmtCM1InetAddress_Type = InetAddress
_CcmH323DevRmtCM1InetAddress_Object = MibTableColumn
ccmH323DevRmtCM1InetAddress = _CcmH323DevRmtCM1InetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 26),
    _CcmH323DevRmtCM1InetAddress_Type()
)
ccmH323DevRmtCM1InetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM1InetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM1InetAddress.setDescription("This object identifies the first remote call manager DNS name or IP address configured for this H323 device. When there is no first remote call manager configured, this object contains an empty string. The type of address for this is identified by ccmH323DevRmtCM1InetAddressType.")
_CcmH323DevRmtCM2InetAddressType_Type = InetAddressType
_CcmH323DevRmtCM2InetAddressType_Object = MibTableColumn
ccmH323DevRmtCM2InetAddressType = _CcmH323DevRmtCM2InetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 27),
    _CcmH323DevRmtCM2InetAddressType_Type()
)
ccmH323DevRmtCM2InetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM2InetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM2InetAddressType.setDescription("This object identifies the IP address type of the second remote call manager. The value of this object is 'unknown(0)' if the second remote call manager is not configured.")
_CcmH323DevRmtCM2InetAddress_Type = InetAddress
_CcmH323DevRmtCM2InetAddress_Object = MibTableColumn
ccmH323DevRmtCM2InetAddress = _CcmH323DevRmtCM2InetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 28),
    _CcmH323DevRmtCM2InetAddress_Type()
)
ccmH323DevRmtCM2InetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM2InetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM2InetAddress.setDescription("This object identifies the second remote call manager DNS name or IP address configured for this H323 device. When there is no second remote call manager configured, this object contains an empty string. The type of address for this is identified by ccmH323DevRmtCM2InetAddressType.")
_CcmH323DevRmtCM3InetAddressType_Type = InetAddressType
_CcmH323DevRmtCM3InetAddressType_Object = MibTableColumn
ccmH323DevRmtCM3InetAddressType = _CcmH323DevRmtCM3InetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 29),
    _CcmH323DevRmtCM3InetAddressType_Type()
)
ccmH323DevRmtCM3InetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM3InetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM3InetAddressType.setDescription("This object identifies the IP address type of the third remote call manager. The value of this object is 'unknown(0)' if the third remote call manager is not configured.")
_CcmH323DevRmtCM3InetAddress_Type = InetAddress
_CcmH323DevRmtCM3InetAddress_Object = MibTableColumn
ccmH323DevRmtCM3InetAddress = _CcmH323DevRmtCM3InetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 30),
    _CcmH323DevRmtCM3InetAddress_Type()
)
ccmH323DevRmtCM3InetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM3InetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevRmtCM3InetAddress.setDescription("This object identifies the third remote call manager DNS name or IP address configured for this H323 device. When there is no third remote call manager configured, this object contains an empty string. The type of address for this is identified by ccmH323DevRmtCM3InetAddressType.")
_CcmH323DevProductTypeIndex_Type = CcmIndexOrZero
_CcmH323DevProductTypeIndex_Object = MibTableColumn
ccmH323DevProductTypeIndex = _CcmH323DevProductTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 31),
    _CcmH323DevProductTypeIndex_Type()
)
ccmH323DevProductTypeIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevProductTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevProductTypeIndex.setDescription("A positive value of this index is used to identify the related product type entry in the ccmProductTypeTable. A value of 0 indicates that the index to the ccmProductTypeTable is Unknown.")
_CcmH323DevUnregReason_Type = CcmDevUnregCauseCode
_CcmH323DevUnregReason_Object = MibTableColumn
ccmH323DevUnregReason = _CcmH323DevUnregReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 32),
    _CcmH323DevUnregReason_Type()
)
ccmH323DevUnregReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevUnregReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevUnregReason.setDescription("The reason code associated with unregistered H323 Device. This is applicable only for H323 devices with gatekeepers configured.")
_CcmH323DevRegFailReason_Type = CcmDevRegFailCauseCode
_CcmH323DevRegFailReason_Object = MibTableColumn
ccmH323DevRegFailReason = _CcmH323DevRegFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 11, 1, 1, 33),
    _CcmH323DevRegFailReason_Type()
)
ccmH323DevRegFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmH323DevRegFailReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DevRegFailReason.setDescription("The reason code associated with registration failed H323 Device. This is applicable only for H323 devices with gatekeepers configured.")
_CcmVoiceMailDeviceInfo_ObjectIdentity = ObjectIdentity
ccmVoiceMailDeviceInfo = _CcmVoiceMailDeviceInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12)
)
_CcmVoiceMailDeviceTable_Object = MibTable
ccmVoiceMailDeviceTable = _CcmVoiceMailDeviceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1)
)
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceTable.setDescription("The table containing a list of all voice messaging devices which have tried to register with the local CUCM at least once. When the local CUCM is restarted, this table will be refreshed.")
_CcmVoiceMailDeviceEntry_Object = MibTableRow
ccmVoiceMailDeviceEntry = _CcmVoiceMailDeviceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1)
)
ccmVoiceMailDeviceEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmVMailDevIndex"),
)
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceEntry.setDescription("An entry (conceptual row) in the VoiceMailDevice Table, containing the information about a particular Voice Messaging Device.")
_CcmVMailDevIndex_Type = CcmIndex
_CcmVMailDevIndex_Object = MibTableColumn
ccmVMailDevIndex = _CcmVMailDevIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 1),
    _CcmVMailDevIndex_Type()
)
ccmVMailDevIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmVMailDevIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevIndex.setDescription("An arbitrary integer, selected by the local CUCM, which identifies a voice messaging device entry in the table.")


class _CcmVMailDevName_Type(SnmpAdminString):
    """Custom type ccmVMailDevName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmVMailDevName_Type.__name__ = "SnmpAdminString"
_CcmVMailDevName_Object = MibTableColumn
ccmVMailDevName = _CcmVMailDevName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 2),
    _CcmVMailDevName_Type()
)
ccmVMailDevName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevName.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevName.setDescription("The name of the Voice Messaging Device. This name is assigned to the Voice Messaging Device when it is added to the CallManager.")
_CcmVMailDevProductId_Type = CcmDeviceProductId
_CcmVMailDevProductId_Object = MibTableColumn
ccmVMailDevProductId = _CcmVMailDevProductId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 3),
    _CcmVMailDevProductId_Type()
)
ccmVMailDevProductId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevProductId.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmVMailDevProductId.setDescription("The product identifier of the Voice Messaging device.")


class _CcmVMailDevDescription_Type(SnmpAdminString):
    """Custom type ccmVMailDevDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcmVMailDevDescription_Type.__name__ = "SnmpAdminString"
_CcmVMailDevDescription_Object = MibTableColumn
ccmVMailDevDescription = _CcmVMailDevDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 4),
    _CcmVMailDevDescription_Type()
)
ccmVMailDevDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevDescription.setDescription("The description of the Voice Messaging Device. This description is given when the Voice Messaging Device is configured in the CUCM.")
_CcmVMailDevStatus_Type = CcmDeviceStatus
_CcmVMailDevStatus_Object = MibTableColumn
ccmVMailDevStatus = _CcmVMailDevStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 5),
    _CcmVMailDevStatus_Type()
)
ccmVMailDevStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevStatus.setDescription("The status of the Voice Messaging Device. The Voice Messaging Device status changes from unknown to registered when it registers itself with the local CUCM.")
_CcmVMailDevInetAddressType_Type = InetAddressType
_CcmVMailDevInetAddressType_Object = MibTableColumn
ccmVMailDevInetAddressType = _CcmVMailDevInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 6),
    _CcmVMailDevInetAddressType_Type()
)
ccmVMailDevInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevInetAddressType.setDescription("This object identifies the IP address type of the Voice Messaging device. The value of this object is 'unknown(0)'if the IP address of the Voice Messaging device is not available.")
_CcmVMailDevInetAddress_Type = InetAddress
_CcmVMailDevInetAddress_Object = MibTableColumn
ccmVMailDevInetAddress = _CcmVMailDevInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 7),
    _CcmVMailDevInetAddress_Type()
)
ccmVMailDevInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevInetAddress.setDescription("This object identifies the IP Address of the Voice Messaging Device. If the IP Address is not available then this object contains an empty string. The type of address for this is identified by ccmVMailDevInetAddressType.")
_CcmVMailDevStatusReason_Type = CcmDevFailCauseCode
_CcmVMailDevStatusReason_Object = MibTableColumn
ccmVMailDevStatusReason = _CcmVMailDevStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 8),
    _CcmVMailDevStatusReason_Type()
)
ccmVMailDevStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevStatusReason.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmVMailDevStatusReason.setDescription("The reason code associated with the Voice Messaging Device status change.")
_CcmVMailDevTimeLastStatusUpdt_Type = DateAndTime
_CcmVMailDevTimeLastStatusUpdt_Object = MibTableColumn
ccmVMailDevTimeLastStatusUpdt = _CcmVMailDevTimeLastStatusUpdt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 9),
    _CcmVMailDevTimeLastStatusUpdt_Type()
)
ccmVMailDevTimeLastStatusUpdt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevTimeLastStatusUpdt.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevTimeLastStatusUpdt.setDescription("The time the status of the voice messaging device changed.")
_CcmVMailDevTimeLastRegistered_Type = DateAndTime
_CcmVMailDevTimeLastRegistered_Object = MibTableColumn
ccmVMailDevTimeLastRegistered = _CcmVMailDevTimeLastRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 10),
    _CcmVMailDevTimeLastRegistered_Type()
)
ccmVMailDevTimeLastRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevTimeLastRegistered.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevTimeLastRegistered.setDescription("The time the Voice Messaging Device has last registered with the call manager.")
_CcmVMailDevProductTypeIndex_Type = CcmIndexOrZero
_CcmVMailDevProductTypeIndex_Object = MibTableColumn
ccmVMailDevProductTypeIndex = _CcmVMailDevProductTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 11),
    _CcmVMailDevProductTypeIndex_Type()
)
ccmVMailDevProductTypeIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevProductTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevProductTypeIndex.setDescription("A positive value of this index is used to identify the related product type entry in the ccmProductTypeTable. A value of 0 indicates that the index to the ccmProductTypeTable is Unknown.")
_CcmVMailDevUnregReason_Type = CcmDevUnregCauseCode
_CcmVMailDevUnregReason_Object = MibTableColumn
ccmVMailDevUnregReason = _CcmVMailDevUnregReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 12),
    _CcmVMailDevUnregReason_Type()
)
ccmVMailDevUnregReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevUnregReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevUnregReason.setDescription("The reason code associated with unregistered Voice Messaging Device.")
_CcmVMailDevRegFailReason_Type = CcmDevRegFailCauseCode
_CcmVMailDevRegFailReason_Object = MibTableColumn
ccmVMailDevRegFailReason = _CcmVMailDevRegFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 1, 1, 13),
    _CcmVMailDevRegFailReason_Type()
)
ccmVMailDevRegFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevRegFailReason.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevRegFailReason.setDescription("The reason code associated with registration failed Voice Messaging Device.")
_CcmVoiceMailDeviceDirNumTable_Object = MibTable
ccmVoiceMailDeviceDirNumTable = _CcmVoiceMailDeviceDirNumTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 2)
)
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceDirNumTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceDirNumTable.setDescription("The table containing a list of directory numbers that are assigned to all of the registered and unregistered Voice Messaging Devices in the ccmVoiceMailDeviceTable.")
_CcmVoiceMailDeviceDirNumEntry_Object = MibTableRow
ccmVoiceMailDeviceDirNumEntry = _CcmVoiceMailDeviceDirNumEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 2, 1)
)
ccmVoiceMailDeviceDirNumEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmVMailDevIndex"),
    (0, "CISCO-CCM-MIB", "ccmVMailDevDirNumIndex"),
)
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceDirNumEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceDirNumEntry.setDescription("An entry (conceptual row) in the VoiceMailDirNum Table, has the associated directory number for a Voice Messaging Device.")
_CcmVMailDevDirNumIndex_Type = CcmIndex
_CcmVMailDevDirNumIndex_Object = MibTableColumn
ccmVMailDevDirNumIndex = _CcmVMailDevDirNumIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 2, 1, 1),
    _CcmVMailDevDirNumIndex_Type()
)
ccmVMailDevDirNumIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmVMailDevDirNumIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevDirNumIndex.setDescription("An arbitrary integer, selected by the local system, which identifies a Directory Number of a Voice Messaging Device.")


class _CcmVMailDevDirNum_Type(SnmpAdminString):
    """Custom type ccmVMailDevDirNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 24),
    )


_CcmVMailDevDirNum_Type.__name__ = "SnmpAdminString"
_CcmVMailDevDirNum_Object = MibTableColumn
ccmVMailDevDirNum = _CcmVMailDevDirNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 12, 2, 1, 2),
    _CcmVMailDevDirNum_Type()
)
ccmVMailDevDirNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmVMailDevDirNum.setStatus("current")
if mibBuilder.loadTexts:
    ccmVMailDevDirNum.setDescription("The Directory Number of the Voice Messaging Device.")
_CcmQualityReportAlarmConfigInfo_ObjectIdentity = ObjectIdentity
ccmQualityReportAlarmConfigInfo = _CcmQualityReportAlarmConfigInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 13)
)


class _CcmQualityReportAlarmEnable_Type(TruthValue):
    """Custom type ccmQualityReportAlarmEnable based on TruthValue"""
    defaultValue = 1


_CcmQualityReportAlarmEnable_Type.__name__ = "TruthValue"
_CcmQualityReportAlarmEnable_Object = MibScalar
ccmQualityReportAlarmEnable = _CcmQualityReportAlarmEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 13, 1),
    _CcmQualityReportAlarmEnable_Type()
)
ccmQualityReportAlarmEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmQualityReportAlarmEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmQualityReportAlarmEnable.setDescription("Allows the generation of the quality report alarm. true(1): Enabling this object will allow the CUCM agent to generate the ccmQualityReport alarm. This is the default value. false(2): Disabling this object will stop the generation of the ccmQualityReport alarm by the CUCM agent.")
_CcmSIPDeviceInfo_ObjectIdentity = ObjectIdentity
ccmSIPDeviceInfo = _CcmSIPDeviceInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14)
)
_CcmSIPDeviceTable_Object = MibTable
ccmSIPDeviceTable = _CcmSIPDeviceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1)
)
if mibBuilder.loadTexts:
    ccmSIPDeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPDeviceTable.setDescription("The table containing a list of all SIP trunk in the CUCM cluster which the local CUCM is aware of. When the local CUCM is restarted, this table will be refreshed. If the local CUCM is down, then this table will be empty.")
_CcmSIPDeviceEntry_Object = MibTableRow
ccmSIPDeviceEntry = _CcmSIPDeviceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1)
)
ccmSIPDeviceEntry.setIndexNames(
    (0, "CISCO-CCM-MIB", "ccmSIPDevIndex"),
)
if mibBuilder.loadTexts:
    ccmSIPDeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPDeviceEntry.setDescription("An entry (conceptual row) in the SIP Device Table, containing the information about a particular SIP Trunk Device.")
_CcmSIPDevIndex_Type = CcmIndex
_CcmSIPDevIndex_Object = MibTableColumn
ccmSIPDevIndex = _CcmSIPDevIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 1),
    _CcmSIPDevIndex_Type()
)
ccmSIPDevIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmSIPDevIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPDevIndex.setDescription("An arbitrary integer, selected by the local CUCM, which identifies a SIP Trunk Device entry in the table.")


class _CcmSIPDevName_Type(SnmpAdminString):
    """Custom type ccmSIPDevName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CcmSIPDevName_Type.__name__ = "SnmpAdminString"
_CcmSIPDevName_Object = MibTableColumn
ccmSIPDevName = _CcmSIPDevName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 2),
    _CcmSIPDevName_Type()
)
ccmSIPDevName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPDevName.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPDevName.setDescription("The device name assigned to the SIP Trunk Device. This name is assigned when a new SIP Trunk device is added to the CallManager.")
_CcmSIPDevProductTypeIndex_Type = CcmIndexOrZero
_CcmSIPDevProductTypeIndex_Object = MibTableColumn
ccmSIPDevProductTypeIndex = _CcmSIPDevProductTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 3),
    _CcmSIPDevProductTypeIndex_Type()
)
ccmSIPDevProductTypeIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPDevProductTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPDevProductTypeIndex.setDescription("A positive value of this index is used to identify the related product type entry in the ccmProductTypeTable. A value of 0 indicates that the index to the ccmProductTypeTable is Unknown.")


class _CcmSIPDevDescription_Type(SnmpAdminString):
    """Custom type ccmSIPDevDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcmSIPDevDescription_Type.__name__ = "SnmpAdminString"
_CcmSIPDevDescription_Object = MibTableColumn
ccmSIPDevDescription = _CcmSIPDevDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 4),
    _CcmSIPDevDescription_Type()
)
ccmSIPDevDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPDevDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPDevDescription.setDescription("A description of the SIP Trunk device. This description is given when the SIP Trunk device is configured in the CUCM.")
_CcmSIPDevInetAddressType_Type = InetAddressType
_CcmSIPDevInetAddressType_Object = MibTableColumn
ccmSIPDevInetAddressType = _CcmSIPDevInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 5),
    _CcmSIPDevInetAddressType_Type()
)
ccmSIPDevInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPDevInetAddressType.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmSIPDevInetAddressType.setDescription("Identifies the IP address type of the SIP Trunk Device.")
_CcmSIPDevInetAddress_Type = InetAddress
_CcmSIPDevInetAddress_Object = MibTableColumn
ccmSIPDevInetAddress = _CcmSIPDevInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 6),
    _CcmSIPDevInetAddress_Type()
)
ccmSIPDevInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPDevInetAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmSIPDevInetAddress.setDescription("Identifies last known IP Address of the SIP Trunk device. The type of address for this is identified by ccmSIPDevInetAddressType.")
_CcmSIPInTransportProtocolType_Type = CcmSIPTransportProtocolType
_CcmSIPInTransportProtocolType_Object = MibTableColumn
ccmSIPInTransportProtocolType = _CcmSIPInTransportProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 7),
    _CcmSIPInTransportProtocolType_Type()
)
ccmSIPInTransportProtocolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPInTransportProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPInTransportProtocolType.setDescription("Specifies the transport protocol type used by CallManager for setting up incoming SIP call.")
_CcmSIPInPortNumber_Type = InetPortNumber
_CcmSIPInPortNumber_Object = MibTableColumn
ccmSIPInPortNumber = _CcmSIPInPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 8),
    _CcmSIPInPortNumber_Type()
)
ccmSIPInPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPInPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPInPortNumber.setDescription("Specifies the port number used by CallManager for setting up incoming SIP call.")
_CcmSIPOutTransportProtocolType_Type = CcmSIPTransportProtocolType
_CcmSIPOutTransportProtocolType_Object = MibTableColumn
ccmSIPOutTransportProtocolType = _CcmSIPOutTransportProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 9),
    _CcmSIPOutTransportProtocolType_Type()
)
ccmSIPOutTransportProtocolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPOutTransportProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPOutTransportProtocolType.setDescription("Specifies the transport protocol type used by CallManager for setting up outgoing SIP call.")
_CcmSIPOutPortNumber_Type = InetPortNumber
_CcmSIPOutPortNumber_Object = MibTableColumn
ccmSIPOutPortNumber = _CcmSIPOutPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 10),
    _CcmSIPOutPortNumber_Type()
)
ccmSIPOutPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPOutPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPOutPortNumber.setDescription("Specifies the port number used by CallManager for setting up outgoing SIP call.")
_CcmSIPDevInetAddressIPv4_Type = InetAddressIPv4
_CcmSIPDevInetAddressIPv4_Object = MibTableColumn
ccmSIPDevInetAddressIPv4 = _CcmSIPDevInetAddressIPv4_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 11),
    _CcmSIPDevInetAddressIPv4_Type()
)
ccmSIPDevInetAddressIPv4.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPDevInetAddressIPv4.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPDevInetAddressIPv4.setDescription("This object identifies the last known primary IPv4 address of the SIP Trunk Device. This object contains value zero if IPV4 address is not available")
_CcmSIPDevInetAddressIPv6_Type = InetAddressIPv6
_CcmSIPDevInetAddressIPv6_Object = MibTableColumn
ccmSIPDevInetAddressIPv6 = _CcmSIPDevInetAddressIPv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 1, 14, 1, 1, 12),
    _CcmSIPDevInetAddressIPv6_Type()
)
ccmSIPDevInetAddressIPv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSIPDevInetAddressIPv6.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPDevInetAddressIPv6.setDescription("This object identifies the last known primary IPv6 address of the SIP Trunk Device. This object contains value zero if IPV6 address is not available")
_CcmMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ccmMIBNotificationPrefix = _CcmMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2)
)
_CcmMIBNotifications_ObjectIdentity = ObjectIdentity
ccmMIBNotifications = _CcmMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0)
)
_CiscoCcmMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCcmMIBConformance = _CiscoCcmMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3)
)
_CiscoCcmMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCcmMIBCompliances = _CiscoCcmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 1)
)
_CiscoCcmMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCcmMIBGroups = _CiscoCcmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2)
)

# Managed Objects groups

ccmInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 1)
)
ccmInfoGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmGroupName"),
        ("CISCO-CCM-MIB", "ccmGroupTftpDefault"),
        ("CISCO-CCM-MIB", "ccmName"),
        ("CISCO-CCM-MIB", "ccmDescription"),
        ("CISCO-CCM-MIB", "ccmVersion"),
        ("CISCO-CCM-MIB", "ccmStatus"),
        ("CISCO-CCM-MIB", "ccmCMGroupMappingCMPriority"),
        ("CISCO-CCM-MIB", "ccmRegionName"),
        ("CISCO-CCM-MIB", "ccmRegionAvailableBandWidth"),
        ("CISCO-CCM-MIB", "ccmTimeZoneName"),
        ("CISCO-CCM-MIB", "ccmTimeZoneOffset"),
        ("CISCO-CCM-MIB", "ccmDevicePoolName"),
        ("CISCO-CCM-MIB", "ccmDevicePoolRegionIndex"),
        ("CISCO-CCM-MIB", "ccmDevicePoolTimeZoneIndex"),
        ("CISCO-CCM-MIB", "ccmDevicePoolGroupIndex"))
)
if mibBuilder.loadTexts:
    ccmInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmInfoGroup.setDescription("A collection of objects which provide info about all CallManagers and its related information within a call manager cluster. It comprises of all the CallManager tables, apart from Region, TimeZone and Device Pool tables.")

ccmPhoneInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 2)
)
ccmPhoneInfoGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmPhonePhysicalAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneType"),
        ("CISCO-CCM-MIB", "ccmPhoneDescription"),
        ("CISCO-CCM-MIB", "ccmPhoneUserName"),
        ("CISCO-CCM-MIB", "ccmPhoneIpAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneStatus"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmPhoneE911Location"),
        ("CISCO-CCM-MIB", "ccmPhoneLoadID"),
        ("CISCO-CCM-MIB", "ccmPhoneLastError"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastError"),
        ("CISCO-CCM-MIB", "ccmPhoneDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneExtension"),
        ("CISCO-CCM-MIB", "ccmPhoneExtensionIpAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneExtensionMultiLines"),
        ("CISCO-CCM-MIB", "ccmActivePhones"),
        ("CISCO-CCM-MIB", "ccmInActivePhones"))
)
if mibBuilder.loadTexts:
    ccmPhoneInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneInfoGroup.setDescription("A collection of objects which provide info about all phones within the scope of a CallManager. It comprises of the Phone and Phone Extension tables.")

ccmGatewayInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 3)
)
ccmGatewayInfoGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmGatewayName"),
        ("CISCO-CCM-MIB", "ccmGatewayType"),
        ("CISCO-CCM-MIB", "ccmGatewayDescription"),
        ("CISCO-CCM-MIB", "ccmGatewayStatus"),
        ("CISCO-CCM-MIB", "ccmGatewayDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayTrunkType"),
        ("CISCO-CCM-MIB", "ccmGatewayTrunkName"),
        ("CISCO-CCM-MIB", "ccmTrunkGatewayIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayTrunkStatus"),
        ("CISCO-CCM-MIB", "ccmActiveGateways"),
        ("CISCO-CCM-MIB", "ccmInActiveGateways"))
)
if mibBuilder.loadTexts:
    ccmGatewayInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayInfoGroup.setDescription("A collection of objects which provide info about all Gateways and Gateway Trunks within the scope of a CallManager. It comprises of the Gateway and Gateway Trunk tables.")

ccmInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 4)
)
ccmInfoGroupRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmGroupName"),
        ("CISCO-CCM-MIB", "ccmGroupTftpDefault"),
        ("CISCO-CCM-MIB", "ccmName"),
        ("CISCO-CCM-MIB", "ccmDescription"),
        ("CISCO-CCM-MIB", "ccmVersion"),
        ("CISCO-CCM-MIB", "ccmStatus"),
        ("CISCO-CCM-MIB", "ccmInetAddressType"),
        ("CISCO-CCM-MIB", "ccmInetAddress"),
        ("CISCO-CCM-MIB", "ccmClusterId"),
        ("CISCO-CCM-MIB", "ccmCMGroupMappingCMPriority"),
        ("CISCO-CCM-MIB", "ccmRegionName"),
        ("CISCO-CCM-MIB", "ccmRegionAvailableBandWidth"),
        ("CISCO-CCM-MIB", "ccmTimeZoneName"),
        ("CISCO-CCM-MIB", "ccmTimeZoneOffset"),
        ("CISCO-CCM-MIB", "ccmDevicePoolName"),
        ("CISCO-CCM-MIB", "ccmDevicePoolRegionIndex"),
        ("CISCO-CCM-MIB", "ccmDevicePoolTimeZoneIndex"),
        ("CISCO-CCM-MIB", "ccmDevicePoolGroupIndex"))
)
if mibBuilder.loadTexts:
    ccmInfoGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmInfoGroupRev1.setDescription("A collection of objects which provide info about all CallManagers and its related information within a call manager cluster. It comprises of all the CallManager tables, apart from Region, TimeZone and Device Pool tables.")

ccmPhoneInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 5)
)
ccmPhoneInfoGroupRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmPhonePhysicalAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneType"),
        ("CISCO-CCM-MIB", "ccmPhoneDescription"),
        ("CISCO-CCM-MIB", "ccmPhoneUserName"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneStatus"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmPhoneE911Location"),
        ("CISCO-CCM-MIB", "ccmPhoneLoadID"),
        ("CISCO-CCM-MIB", "ccmPhoneLastError"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastError"),
        ("CISCO-CCM-MIB", "ccmPhoneDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneExtension"),
        ("CISCO-CCM-MIB", "ccmPhoneExtensionInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneExtensionInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneExtensionMultiLines"),
        ("CISCO-CCM-MIB", "ccmActivePhones"),
        ("CISCO-CCM-MIB", "ccmInActivePhones"))
)
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev1.setDescription("A collection of objects which provide info about all phones within the scope of a CallManager. It comprises of the Phone and Phone Extension tables.")

ccmGatewayInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 6)
)
ccmGatewayInfoGroupRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmGatewayName"),
        ("CISCO-CCM-MIB", "ccmGatewayType"),
        ("CISCO-CCM-MIB", "ccmGatewayDescription"),
        ("CISCO-CCM-MIB", "ccmGatewayStatus"),
        ("CISCO-CCM-MIB", "ccmGatewayDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddressType"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddress"),
        ("CISCO-CCM-MIB", "ccmActiveGateways"),
        ("CISCO-CCM-MIB", "ccmInActiveGateways"))
)
if mibBuilder.loadTexts:
    ccmGatewayInfoGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayInfoGroupRev1.setDescription("A collection of objects which provide info about all Gateways and Gateway Trunks within the scope of a CallManager. It comprises of the Gateway and Gateway Trunk tables.")

ccmMediaDeviceInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 7)
)
ccmMediaDeviceInfoGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmMediaDeviceName"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceType"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceDescription"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceStatus"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInetAddressType"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInetAddress"))
)
if mibBuilder.loadTexts:
    ccmMediaDeviceInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmMediaDeviceInfoGroup.setDescription("A collection of objects which provide info about all Media Devices within the scope of a CallManager. It comprises of the MediaDevice table.")

ccmGatekeeperInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 8)
)
ccmGatekeeperInfoGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmGatekeeperName"),
        ("CISCO-CCM-MIB", "ccmGatekeeperType"),
        ("CISCO-CCM-MIB", "ccmGatekeeperDescription"),
        ("CISCO-CCM-MIB", "ccmGatekeeperStatus"),
        ("CISCO-CCM-MIB", "ccmGatekeeperDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmGatekeeperInetAddressType"),
        ("CISCO-CCM-MIB", "ccmGatekeeperInetAddress"))
)
if mibBuilder.loadTexts:
    ccmGatekeeperInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatekeeperInfoGroup.setDescription("A collection of objects which provide info about all Gatekeeper within the scope of a CallManager. It comprises of the Gatekeeper table.")

ccmCTIDeviceInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 9)
)
ccmCTIDeviceInfoGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmCTIDeviceName"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceType"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDescription"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceStatus"),
        ("CISCO-CCM-MIB", "ccmCTIDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInetAddressType"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInetAddress"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceAppInfo"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDirNum"))
)
if mibBuilder.loadTexts:
    ccmCTIDeviceInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmCTIDeviceInfoGroup.setDescription("A collection of objects which provide info about all CTI Devices within the scope of a CallManager. It comprises of the ccmCTIDevice and ccmCTIDeviceDirNum tables.")

ccmNotificationsInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 10)
)
ccmNotificationsInfoGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmCallManagerAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailures"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedTime"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedName"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedAlarmInterval"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhoneUpdates"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusPhoneIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTime"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateType"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateAlarmInterv"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateStorePeriod"),
        ("CISCO-CCM-MIB", "ccmGatewayAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmGatewayFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmMediaResourceType"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListName"),
        ("CISCO-CCM-MIB", "ccmRouteListName"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfL2Status"))
)
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroup.setDescription("A collection of objects which provide info about all the Notifications generated by the CUCM Agent.")

ccmInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 12)
)
ccmInfoGroupRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmGroupName"),
        ("CISCO-CCM-MIB", "ccmGroupTftpDefault"),
        ("CISCO-CCM-MIB", "ccmName"),
        ("CISCO-CCM-MIB", "ccmDescription"),
        ("CISCO-CCM-MIB", "ccmVersion"),
        ("CISCO-CCM-MIB", "ccmStatus"),
        ("CISCO-CCM-MIB", "ccmInetAddressType"),
        ("CISCO-CCM-MIB", "ccmInetAddress"),
        ("CISCO-CCM-MIB", "ccmClusterId"),
        ("CISCO-CCM-MIB", "ccmCMGroupMappingCMPriority"),
        ("CISCO-CCM-MIB", "ccmRegionName"),
        ("CISCO-CCM-MIB", "ccmRegionAvailableBandWidth"),
        ("CISCO-CCM-MIB", "ccmTimeZoneName"),
        ("CISCO-CCM-MIB", "ccmTimeZoneOffsetHours"),
        ("CISCO-CCM-MIB", "ccmTimeZoneOffsetMinutes"),
        ("CISCO-CCM-MIB", "ccmDevicePoolName"),
        ("CISCO-CCM-MIB", "ccmDevicePoolRegionIndex"),
        ("CISCO-CCM-MIB", "ccmDevicePoolTimeZoneIndex"),
        ("CISCO-CCM-MIB", "ccmDevicePoolGroupIndex"),
        ("CISCO-CCM-MIB", "ccmCallManagerStartTime"))
)
if mibBuilder.loadTexts:
    ccmInfoGroupRev2.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmInfoGroupRev2.setDescription("A collection of objects which provide info about all CallManagers and its related information within a call manager cluster. It comprises of GroupTable, ccmTable, GroupMappingTable, Region, TimeZone, and Device Pool tables.")

ccmPhoneInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 13)
)
ccmPhoneInfoGroupRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmPhonePhysicalAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneType"),
        ("CISCO-CCM-MIB", "ccmPhoneDescription"),
        ("CISCO-CCM-MIB", "ccmPhoneUserName"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneStatus"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmPhoneE911Location"),
        ("CISCO-CCM-MIB", "ccmPhoneLoadID"),
        ("CISCO-CCM-MIB", "ccmPhoneDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusReason"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmPhoneExtn"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnMultiLines"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnInetAddress"),
        ("CISCO-CCM-MIB", "ccmRegisteredPhones"),
        ("CISCO-CCM-MIB", "ccmUnregisteredPhones"),
        ("CISCO-CCM-MIB", "ccmRejectedPhones"),
        ("CISCO-CCM-MIB", "ccmPhoneTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhoneExtensionTableStateId"))
)
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev2.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev2.setDescription("A collection of objects which provide info about all phones within the scope of the local CallManager. It comprises of the Phone and Phone Extension tables.")

ccmGatewayInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 14)
)
ccmGatewayInfoGroupRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmGatewayName"),
        ("CISCO-CCM-MIB", "ccmGatewayType"),
        ("CISCO-CCM-MIB", "ccmGatewayDescription"),
        ("CISCO-CCM-MIB", "ccmGatewayStatus"),
        ("CISCO-CCM-MIB", "ccmGatewayDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddressType"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddress"),
        ("CISCO-CCM-MIB", "ccmGatewayProductId"),
        ("CISCO-CCM-MIB", "ccmGatewayStatusReason"),
        ("CISCO-CCM-MIB", "ccmGatewayTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmGatewayTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmGatewayDChannelStatus"),
        ("CISCO-CCM-MIB", "ccmGatewayDChannelNumber"),
        ("CISCO-CCM-MIB", "ccmRegisteredGateways"),
        ("CISCO-CCM-MIB", "ccmUnregisteredGateways"),
        ("CISCO-CCM-MIB", "ccmRejectedGateways"),
        ("CISCO-CCM-MIB", "ccmGatewayTableStateId"))
)
if mibBuilder.loadTexts:
    ccmGatewayInfoGroupRev2.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmGatewayInfoGroupRev2.setDescription("A collection of objects which provide info about all Gateways within the scope of the local CallManager. It comprises of the Gateway table.")

ccmMediaDeviceInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 15)
)
ccmMediaDeviceInfoGroupRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmMediaDeviceName"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceType"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceDescription"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceStatus"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInetAddressType"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInetAddress"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceStatusReason"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmRegisteredMediaDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredMediaDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedMediaDevices"))
)
if mibBuilder.loadTexts:
    ccmMediaDeviceInfoGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmMediaDeviceInfoGroupRev1.setDescription("A collection of objects which provide info about all Media Devices within the scope of the local CallManager. It comprises of the MediaDevice table.")

ccmCTIDeviceInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 16)
)
ccmCTIDeviceInfoGroupRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmCTIDeviceName"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceType"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDescription"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceStatus"),
        ("CISCO-CCM-MIB", "ccmCTIDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInetAddressType"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInetAddress"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceStatusReason"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDirNum"),
        ("CISCO-CCM-MIB", "ccmRegisteredCTIDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredCTIDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedCTIDevices"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTableStateId"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDirNumTableStateId"))
)
if mibBuilder.loadTexts:
    ccmCTIDeviceInfoGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmCTIDeviceInfoGroupRev1.setDescription("A collection of objects which provide info about all CTI Devices within the scope of the local CallManager. It comprises of the ccmCTIDevice and ccmCTIDeviceDirNum tables.")

ccmH323DeviceInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 17)
)
ccmH323DeviceInfoGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmH323DevName"),
        ("CISCO-CCM-MIB", "ccmH323DevProductId"),
        ("CISCO-CCM-MIB", "ccmH323DevDescription"),
        ("CISCO-CCM-MIB", "ccmH323DevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevCnfgGKInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevCnfgGKInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK1InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK1InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK2InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK2InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK3InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK3InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK4InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK4InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK5InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK5InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevActGKInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevActGKInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevStatus"),
        ("CISCO-CCM-MIB", "ccmH323DevStatusReason"),
        ("CISCO-CCM-MIB", "ccmH323DevTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmH323DevTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM1InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM1InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM2InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM2InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM3InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM3InetAddress"))
)
if mibBuilder.loadTexts:
    ccmH323DeviceInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmH323DeviceInfoGroup.setDescription("A collection of objects which provide info about all H323 devices within the scope of the local CallManager. It comprises of the H323Device table.")

ccmVoiceMailDeviceInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 18)
)
ccmVoiceMailDeviceInfoGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmVMailDevName"),
        ("CISCO-CCM-MIB", "ccmVMailDevProductId"),
        ("CISCO-CCM-MIB", "ccmVMailDevDescription"),
        ("CISCO-CCM-MIB", "ccmVMailDevStatus"),
        ("CISCO-CCM-MIB", "ccmVMailDevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmVMailDevInetAddress"),
        ("CISCO-CCM-MIB", "ccmVMailDevStatusReason"),
        ("CISCO-CCM-MIB", "ccmVMailDevTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmVMailDevTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmVMailDevDirNum"),
        ("CISCO-CCM-MIB", "ccmRegisteredVoiceMailDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredVoiceMailDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedVoiceMailDevices"))
)
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceInfoGroup.setDescription("A collection of objects which provide info about all Voice Messaging Devices within the scope of the local CallManager. It comprises of the ccmVoiceMailDevice and ccmVoiceMailDirNum tables.")

ccmNotificationsInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 19)
)
ccmNotificationsInfoGroupRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmCallManagerAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailures"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedTime"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedMacAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedAlarmInterval"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhFailedTblLastAddedIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneUpdates"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusPhoneIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTime"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateType"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateReason"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateAlarmInterv"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhStatUpdtTblLastAddedIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmGatewayFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmMediaResourceType"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListName"),
        ("CISCO-CCM-MIB", "ccmRouteListName"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfL2Status"))
)
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroupRev1.setDescription("A collection of objects which provide info about all the Notifications generated by the CUCM Agent.")

ccmInfoGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 20)
)
ccmInfoGroupRev3.setObjects(
      *(("CISCO-CCM-MIB", "ccmGroupName"),
        ("CISCO-CCM-MIB", "ccmGroupTftpDefault"),
        ("CISCO-CCM-MIB", "ccmName"),
        ("CISCO-CCM-MIB", "ccmDescription"),
        ("CISCO-CCM-MIB", "ccmVersion"),
        ("CISCO-CCM-MIB", "ccmStatus"),
        ("CISCO-CCM-MIB", "ccmInetAddressType"),
        ("CISCO-CCM-MIB", "ccmInetAddress"),
        ("CISCO-CCM-MIB", "ccmClusterId"),
        ("CISCO-CCM-MIB", "ccmCMGroupMappingCMPriority"),
        ("CISCO-CCM-MIB", "ccmRegionName"),
        ("CISCO-CCM-MIB", "ccmRegionAvailableBandWidth"),
        ("CISCO-CCM-MIB", "ccmTimeZoneName"),
        ("CISCO-CCM-MIB", "ccmTimeZoneOffsetHours"),
        ("CISCO-CCM-MIB", "ccmTimeZoneOffsetMinutes"),
        ("CISCO-CCM-MIB", "ccmDevicePoolName"),
        ("CISCO-CCM-MIB", "ccmDevicePoolRegionIndex"),
        ("CISCO-CCM-MIB", "ccmDevicePoolTimeZoneIndex"),
        ("CISCO-CCM-MIB", "ccmDevicePoolGroupIndex"),
        ("CISCO-CCM-MIB", "ccmProductType"),
        ("CISCO-CCM-MIB", "ccmProductName"),
        ("CISCO-CCM-MIB", "ccmProductCategory"),
        ("CISCO-CCM-MIB", "ccmCallManagerStartTime"),
        ("CISCO-CCM-MIB", "ccmSystemVersion"),
        ("CISCO-CCM-MIB", "ccmInstallationId"))
)
if mibBuilder.loadTexts:
    ccmInfoGroupRev3.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmInfoGroupRev3.setDescription("A collection of objects which provide info about all CallManagers and its related information within a call manager cluster. It comprises of GroupTable, ccmTable, GroupMappingTable, Region, TimeZone, Device Pool and ProductType tables.")

ccmNotificationsInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 21)
)
ccmNotificationsInfoGroupRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmCallManagerAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailures"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedTime"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedMacAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedAlarmInterval"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhFailedTblLastAddedIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneUpdates"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusPhoneIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTime"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateType"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateReason"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateAlarmInterv"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhStatUpdtTblLastAddedIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmGatewayFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmMediaResourceType"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListName"),
        ("CISCO-CCM-MIB", "ccmRouteListName"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfL2Status"),
        ("CISCO-CCM-MIB", "ccmMaliciousCallAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledPartyName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledPartyNumber"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledDeviceName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingPartyName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingPartyNumber"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingDeviceName"),
        ("CISCO-CCM-MIB", "ccmMaliCallTime"),
        ("CISCO-CCM-MIB", "ccmQualityReportAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmQualityRprtSourceDevName"),
        ("CISCO-CCM-MIB", "ccmQualityRprtClusterId"),
        ("CISCO-CCM-MIB", "ccmQualityRprtCategory"),
        ("CISCO-CCM-MIB", "ccmQualityRprtReasonCode"),
        ("CISCO-CCM-MIB", "ccmQualityRprtTime"))
)
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroupRev2.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroupRev2.setDescription("A collection of objects which provide info about all the Notifications generated by the CUCM Agent.")

ccmSIPDeviceInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 23)
)
ccmSIPDeviceInfoGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmSIPDevName"),
        ("CISCO-CCM-MIB", "ccmSIPDevProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmSIPDevDescription"),
        ("CISCO-CCM-MIB", "ccmSIPDevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmSIPDevInetAddress"))
)
if mibBuilder.loadTexts:
    ccmSIPDeviceInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmSIPDeviceInfoGroup.setDescription("A collection of objects which provide info about all SIP devices within the scope of the local CallManager. It comprises of the SIP Device table.")

ccmPhoneInfoGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 24)
)
ccmPhoneInfoGroupRev3.setObjects(
      *(("CISCO-CCM-MIB", "ccmPhonePhysicalAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneDescription"),
        ("CISCO-CCM-MIB", "ccmPhoneUserName"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneStatus"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmPhoneE911Location"),
        ("CISCO-CCM-MIB", "ccmPhoneLoadID"),
        ("CISCO-CCM-MIB", "ccmPhoneDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusReason"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmPhoneProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneExtn"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnMultiLines"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnInetAddress"),
        ("CISCO-CCM-MIB", "ccmRegisteredPhones"),
        ("CISCO-CCM-MIB", "ccmUnregisteredPhones"),
        ("CISCO-CCM-MIB", "ccmRejectedPhones"),
        ("CISCO-CCM-MIB", "ccmPhoneTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhoneExtensionTableStateId"))
)
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev3.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev3.setDescription("A collection of objects which provide info about all phones within the scope of the local CallManager. It comprises of the Phone and Phone Extension tables.")

ccmGatewayInfoGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 25)
)
ccmGatewayInfoGroupRev3.setObjects(
      *(("CISCO-CCM-MIB", "ccmGatewayName"),
        ("CISCO-CCM-MIB", "ccmGatewayDescription"),
        ("CISCO-CCM-MIB", "ccmGatewayStatus"),
        ("CISCO-CCM-MIB", "ccmGatewayDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddressType"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddress"),
        ("CISCO-CCM-MIB", "ccmGatewayStatusReason"),
        ("CISCO-CCM-MIB", "ccmGatewayTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmGatewayTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmGatewayDChannelStatus"),
        ("CISCO-CCM-MIB", "ccmGatewayDChannelNumber"),
        ("CISCO-CCM-MIB", "ccmGatewayProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmRegisteredGateways"),
        ("CISCO-CCM-MIB", "ccmUnregisteredGateways"),
        ("CISCO-CCM-MIB", "ccmRejectedGateways"),
        ("CISCO-CCM-MIB", "ccmGatewayTableStateId"))
)
if mibBuilder.loadTexts:
    ccmGatewayInfoGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmGatewayInfoGroupRev3.setDescription("A collection of objects which provide info about all Gateways within the scope of the local CallManager. It comprises of the Gateway table.")

ccmMediaDeviceInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 26)
)
ccmMediaDeviceInfoGroupRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmMediaDeviceName"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceDescription"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceStatus"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInetAddressType"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInetAddress"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceStatusReason"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmRegisteredMediaDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredMediaDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedMediaDevices"))
)
if mibBuilder.loadTexts:
    ccmMediaDeviceInfoGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmMediaDeviceInfoGroupRev2.setDescription("A collection of objects which provide info about all Media Devices within the scope of the local CallManager. It comprises of the MediaDevice table.")

ccmCTIDeviceInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 27)
)
ccmCTIDeviceInfoGroupRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmCTIDeviceName"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDescription"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceStatus"),
        ("CISCO-CCM-MIB", "ccmCTIDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInetAddressType"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInetAddress"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceStatusReason"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDirNum"),
        ("CISCO-CCM-MIB", "ccmRegisteredCTIDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredCTIDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedCTIDevices"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTableStateId"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDirNumTableStateId"))
)
if mibBuilder.loadTexts:
    ccmCTIDeviceInfoGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmCTIDeviceInfoGroupRev2.setDescription("A collection of objects which provide info about all CTI Devices within the scope of the local CallManager. It comprises of the ccmCTIDevice and ccmCTIDeviceDirNum tables.")

ccmH323DeviceInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 28)
)
ccmH323DeviceInfoGroupRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmH323DevName"),
        ("CISCO-CCM-MIB", "ccmH323DevDescription"),
        ("CISCO-CCM-MIB", "ccmH323DevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevCnfgGKInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevCnfgGKInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK1InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK1InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK2InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK2InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK3InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK3InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK4InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK4InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK5InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK5InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevActGKInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevActGKInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevStatus"),
        ("CISCO-CCM-MIB", "ccmH323DevStatusReason"),
        ("CISCO-CCM-MIB", "ccmH323DevTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmH323DevTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM1InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM1InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM2InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM2InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM3InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM3InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevProductTypeIndex"))
)
if mibBuilder.loadTexts:
    ccmH323DeviceInfoGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccmH323DeviceInfoGroupRev1.setDescription("A collection of objects which provide info about all H323 devices within the scope of the local CallManager. It comprises of the H323Device table.")

ccmVoiceMailDeviceInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 29)
)
ccmVoiceMailDeviceInfoGroupRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmVMailDevName"),
        ("CISCO-CCM-MIB", "ccmVMailDevDescription"),
        ("CISCO-CCM-MIB", "ccmVMailDevStatus"),
        ("CISCO-CCM-MIB", "ccmVMailDevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmVMailDevInetAddress"),
        ("CISCO-CCM-MIB", "ccmVMailDevStatusReason"),
        ("CISCO-CCM-MIB", "ccmVMailDevTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmVMailDevTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmVMailDevProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmVMailDevDirNum"),
        ("CISCO-CCM-MIB", "ccmRegisteredVoiceMailDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredVoiceMailDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedVoiceMailDevices"))
)
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceInfoGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceInfoGroupRev1.setDescription("A collection of objects which provide info about all Voice Messaging Devices within the scope of the local CallManager. It comprises of the ccmVoiceMailDevice and ccmVoiceMailDirNum tables.")

ccmPhoneInfoGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 30)
)
ccmPhoneInfoGroupRev4.setObjects(
      *(("CISCO-CCM-MIB", "ccmPhonePhysicalAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneDescription"),
        ("CISCO-CCM-MIB", "ccmPhoneUserName"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneStatus"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmPhoneE911Location"),
        ("CISCO-CCM-MIB", "ccmPhoneLoadID"),
        ("CISCO-CCM-MIB", "ccmPhoneDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusReason"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmPhoneProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneProtocol"),
        ("CISCO-CCM-MIB", "ccmPhoneName"),
        ("CISCO-CCM-MIB", "ccmPhoneExtn"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnMultiLines"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnStatus"),
        ("CISCO-CCM-MIB", "ccmRegisteredPhones"),
        ("CISCO-CCM-MIB", "ccmUnregisteredPhones"),
        ("CISCO-CCM-MIB", "ccmRejectedPhones"),
        ("CISCO-CCM-MIB", "ccmPartiallyRegisteredPhones"),
        ("CISCO-CCM-MIB", "ccmPhoneTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhoneExtensionTableStateId"))
)
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev4.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev4.setDescription("A collection of objects which provide info about all phones within the scope of the local CallManager. It comprises of the Phone and Phone Extension tables.")

ccmSIPDeviceInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 31)
)
ccmSIPDeviceInfoGroupRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmSIPDevName"),
        ("CISCO-CCM-MIB", "ccmSIPDevProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmSIPDevDescription"),
        ("CISCO-CCM-MIB", "ccmSIPDevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmSIPDevInetAddress"),
        ("CISCO-CCM-MIB", "ccmSIPInTransportProtocolType"),
        ("CISCO-CCM-MIB", "ccmSIPInPortNumber"),
        ("CISCO-CCM-MIB", "ccmSIPOutTransportProtocolType"),
        ("CISCO-CCM-MIB", "ccmSIPOutPortNumber"))
)
if mibBuilder.loadTexts:
    ccmSIPDeviceInfoGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmSIPDeviceInfoGroupRev1.setDescription("A collection of objects which provide info about all SIP Trunk devices within the scope of the local CallManager. It comprises of the SIP Device table.")

ccmNotificationsInfoGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 32)
)
ccmNotificationsInfoGroupRev3.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmCallManagerAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailures"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedTime"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedMacAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedAlarmInterval"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhFailedTblLastAddedIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneUpdates"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusPhoneIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTime"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateType"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateReason"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateAlarmInterv"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhStatUpdtTblLastAddedIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmGatewayFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmMediaResourceType"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListName"),
        ("CISCO-CCM-MIB", "ccmRouteListName"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfL2Status"),
        ("CISCO-CCM-MIB", "ccmMaliciousCallAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledPartyName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledPartyNumber"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledDeviceName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingPartyName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingPartyNumber"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingDeviceName"),
        ("CISCO-CCM-MIB", "ccmMaliCallTime"),
        ("CISCO-CCM-MIB", "ccmQualityReportAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmQualityRprtSourceDevName"),
        ("CISCO-CCM-MIB", "ccmQualityRprtClusterId"),
        ("CISCO-CCM-MIB", "ccmQualityRprtCategory"),
        ("CISCO-CCM-MIB", "ccmQualityRprtReasonCode"),
        ("CISCO-CCM-MIB", "ccmQualityRprtTime"),
        ("CISCO-CCM-MIB", "ccmTLSDevName"),
        ("CISCO-CCM-MIB", "ccmTLSDevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmTLSDevInetAddress"),
        ("CISCO-CCM-MIB", "ccmTLSConnFailTime"),
        ("CISCO-CCM-MIB", "ccmTLSConnectionFailReasonCode"))
)
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroupRev3.setDescription("A collection of objects which provide info about all the Notifications generated by the CUCM Agent.")

ccmInfoGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 34)
)
ccmInfoGroupRev4.setObjects(
      *(("CISCO-CCM-MIB", "ccmGroupName"),
        ("CISCO-CCM-MIB", "ccmGroupTftpDefault"),
        ("CISCO-CCM-MIB", "ccmName"),
        ("CISCO-CCM-MIB", "ccmDescription"),
        ("CISCO-CCM-MIB", "ccmVersion"),
        ("CISCO-CCM-MIB", "ccmStatus"),
        ("CISCO-CCM-MIB", "ccmInetAddressType"),
        ("CISCO-CCM-MIB", "ccmInetAddress"),
        ("CISCO-CCM-MIB", "ccmClusterId"),
        ("CISCO-CCM-MIB", "ccmCMGroupMappingCMPriority"),
        ("CISCO-CCM-MIB", "ccmRegionName"),
        ("CISCO-CCM-MIB", "ccmRegionAvailableBandWidth"),
        ("CISCO-CCM-MIB", "ccmTimeZoneName"),
        ("CISCO-CCM-MIB", "ccmTimeZoneOffsetHours"),
        ("CISCO-CCM-MIB", "ccmTimeZoneOffsetMinutes"),
        ("CISCO-CCM-MIB", "ccmDevicePoolName"),
        ("CISCO-CCM-MIB", "ccmDevicePoolRegionIndex"),
        ("CISCO-CCM-MIB", "ccmDevicePoolTimeZoneIndex"),
        ("CISCO-CCM-MIB", "ccmDevicePoolGroupIndex"),
        ("CISCO-CCM-MIB", "ccmProductType"),
        ("CISCO-CCM-MIB", "ccmProductName"),
        ("CISCO-CCM-MIB", "ccmProductCategory"),
        ("CISCO-CCM-MIB", "ccmCallManagerStartTime"),
        ("CISCO-CCM-MIB", "ccmSystemVersion"),
        ("CISCO-CCM-MIB", "ccmInstallationId"),
        ("CISCO-CCM-MIB", "ccmInetAddress2Type"),
        ("CISCO-CCM-MIB", "ccmInetAddress2"))
)
if mibBuilder.loadTexts:
    ccmInfoGroupRev4.setStatus("current")
if mibBuilder.loadTexts:
    ccmInfoGroupRev4.setDescription("A collection of objects which provide info about all Cisco Unified Communications Managers and its related information within a CUCM cluster. It comprises of GroupTable, ccmTable, GroupMappingTable, Region, TimeZone, Device Pool and ProductType tables.")

ccmPhoneInfoGroupRev5 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 35)
)
ccmPhoneInfoGroupRev5.setObjects(
      *(("CISCO-CCM-MIB", "ccmPhonePhysicalAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneDescription"),
        ("CISCO-CCM-MIB", "ccmPhoneUserName"),
        ("CISCO-CCM-MIB", "ccmPhoneStatus"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmPhoneE911Location"),
        ("CISCO-CCM-MIB", "ccmPhoneLoadID"),
        ("CISCO-CCM-MIB", "ccmPhoneDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusReason"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmPhoneProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneProtocol"),
        ("CISCO-CCM-MIB", "ccmPhoneName"),
        ("CISCO-CCM-MIB", "ccmPhoneExtn"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnMultiLines"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnStatus"),
        ("CISCO-CCM-MIB", "ccmRegisteredPhones"),
        ("CISCO-CCM-MIB", "ccmUnregisteredPhones"),
        ("CISCO-CCM-MIB", "ccmRejectedPhones"),
        ("CISCO-CCM-MIB", "ccmPartiallyRegisteredPhones"),
        ("CISCO-CCM-MIB", "ccmPhoneTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhoneExtensionTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddressIPv4"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddressIPv6"),
        ("CISCO-CCM-MIB", "ccmPhoneIPv4Attribute"),
        ("CISCO-CCM-MIB", "ccmPhoneIPv6Attribute"),
        ("CISCO-CCM-MIB", "ccmPhoneActiveLoadID"))
)
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev5.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev5.setDescription("A collection of objects which provide info about all phones within the scope of the local Cisco Unified Communications Manager. It comprises of the Phone and Phone Extension tables.")

ccmMediaDeviceInfoGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 36)
)
ccmMediaDeviceInfoGroupRev3.setObjects(
      *(("CISCO-CCM-MIB", "ccmMediaDeviceName"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceDescription"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceStatus"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceStatusReason"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmRegisteredMediaDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredMediaDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedMediaDevices"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInetAddressIPv4"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInetAddressIPv6"))
)
if mibBuilder.loadTexts:
    ccmMediaDeviceInfoGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmMediaDeviceInfoGroupRev3.setDescription("A collection of objects which provide info about all Media Devices within the scope of the local Cisco Unified Communications Manager. It comprises of the MediaDevice table.")

ccmSIPDeviceInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 37)
)
ccmSIPDeviceInfoGroupRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmSIPDevName"),
        ("CISCO-CCM-MIB", "ccmSIPDevProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmSIPDevDescription"),
        ("CISCO-CCM-MIB", "ccmSIPInTransportProtocolType"),
        ("CISCO-CCM-MIB", "ccmSIPInPortNumber"),
        ("CISCO-CCM-MIB", "ccmSIPOutTransportProtocolType"),
        ("CISCO-CCM-MIB", "ccmSIPOutPortNumber"),
        ("CISCO-CCM-MIB", "ccmSIPDevInetAddressIPv4"),
        ("CISCO-CCM-MIB", "ccmSIPDevInetAddressIPv6"),
        ("CISCO-CCM-MIB", "ccmSIPTableEntries"))
)
if mibBuilder.loadTexts:
    ccmSIPDeviceInfoGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ccmSIPDeviceInfoGroupRev2.setDescription("A collection of objects which provide info about all SIP Trunk devices within the scope of the local Cisco Unified Communications Manager. It comprises of the SIP Device table.")

ccmNotificationsInfoGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 38)
)
ccmNotificationsInfoGroupRev4.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmCallManagerAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailures"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedTime"),
        ("CISCO-CCM-MIB", "ccmPhoneFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedMacAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedAlarmInterval"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhFailedTblLastAddedIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneUpdates"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusPhoneIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTime"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateType"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateReason"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateAlarmInterv"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhStatUpdtTblLastAddedIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmGatewayFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmMediaResourceType"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListName"),
        ("CISCO-CCM-MIB", "ccmRouteListName"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfL2Status"),
        ("CISCO-CCM-MIB", "ccmMaliciousCallAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledPartyName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledPartyNumber"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledDeviceName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingPartyName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingPartyNumber"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingDeviceName"),
        ("CISCO-CCM-MIB", "ccmMaliCallTime"),
        ("CISCO-CCM-MIB", "ccmQualityReportAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmQualityRprtSourceDevName"),
        ("CISCO-CCM-MIB", "ccmQualityRprtClusterId"),
        ("CISCO-CCM-MIB", "ccmQualityRprtCategory"),
        ("CISCO-CCM-MIB", "ccmQualityRprtReasonCode"),
        ("CISCO-CCM-MIB", "ccmQualityRprtTime"),
        ("CISCO-CCM-MIB", "ccmTLSDevName"),
        ("CISCO-CCM-MIB", "ccmTLSDevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmTLSDevInetAddress"),
        ("CISCO-CCM-MIB", "ccmTLSConnFailTime"),
        ("CISCO-CCM-MIB", "ccmTLSConnectionFailReasonCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddressIPv4"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddressIPv6"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedIPv4Attribute"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedIPv6Attribute"))
)
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroupRev4.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroupRev4.setDescription("A collection of objects which provide info about all the Notifications generated by the CISCO CUCM Agent.")

ccmH323DeviceInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 39)
)
ccmH323DeviceInfoGroupRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmH323DevName"),
        ("CISCO-CCM-MIB", "ccmH323DevDescription"),
        ("CISCO-CCM-MIB", "ccmH323DevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevCnfgGKInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevCnfgGKInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK1InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK1InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK2InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK2InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK3InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK3InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK4InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK4InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK5InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK5InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevActGKInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevActGKInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevStatus"),
        ("CISCO-CCM-MIB", "ccmH323DevStatusReason"),
        ("CISCO-CCM-MIB", "ccmH323DevTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmH323DevTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM1InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM1InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM2InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM2InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM3InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM3InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmH323TableEntries"))
)
if mibBuilder.loadTexts:
    ccmH323DeviceInfoGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmH323DeviceInfoGroupRev2.setDescription("A collection of objects which provide info about all H323 devices within the scope of the local Cisco Unified Communications Manager. It comprises of the H323Device table.")

ccmCTIDeviceInfoGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 40)
)
ccmCTIDeviceInfoGroupRev3.setObjects(
      *(("CISCO-CCM-MIB", "ccmCTIDeviceName"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDescription"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceStatus"),
        ("CISCO-CCM-MIB", "ccmCTIDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceStatusReason"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDirNum"),
        ("CISCO-CCM-MIB", "ccmRegisteredCTIDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredCTIDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedCTIDevices"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTableStateId"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDirNumTableStateId"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInetAddressIPv4"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInetAddressIPv6"))
)
if mibBuilder.loadTexts:
    ccmCTIDeviceInfoGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmCTIDeviceInfoGroupRev3.setDescription("A collection of objects which provide info about all CTI Devices within the scope of the local CUCM. It comprises of the ccmCTIDevice and ccmCTIDeviceDirNum tables.")

ccmPhoneInfoGroupRev6 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 41)
)
ccmPhoneInfoGroupRev6.setObjects(
      *(("CISCO-CCM-MIB", "ccmPhonePhysicalAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneDescription"),
        ("CISCO-CCM-MIB", "ccmPhoneUserName"),
        ("CISCO-CCM-MIB", "ccmPhoneStatus"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmPhoneE911Location"),
        ("CISCO-CCM-MIB", "ccmPhoneLoadID"),
        ("CISCO-CCM-MIB", "ccmPhoneDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmPhoneProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneProtocol"),
        ("CISCO-CCM-MIB", "ccmPhoneName"),
        ("CISCO-CCM-MIB", "ccmPhoneExtn"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnMultiLines"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnInetAddressType"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnInetAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneExtnStatus"),
        ("CISCO-CCM-MIB", "ccmRegisteredPhones"),
        ("CISCO-CCM-MIB", "ccmUnregisteredPhones"),
        ("CISCO-CCM-MIB", "ccmRejectedPhones"),
        ("CISCO-CCM-MIB", "ccmPartiallyRegisteredPhones"),
        ("CISCO-CCM-MIB", "ccmPhoneTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhoneExtensionTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddressIPv4"),
        ("CISCO-CCM-MIB", "ccmPhoneInetAddressIPv6"),
        ("CISCO-CCM-MIB", "ccmPhoneIPv4Attribute"),
        ("CISCO-CCM-MIB", "ccmPhoneIPv6Attribute"),
        ("CISCO-CCM-MIB", "ccmPhoneActiveLoadID"),
        ("CISCO-CCM-MIB", "ccmPhoneUnregReason"),
        ("CISCO-CCM-MIB", "ccmPhoneRegFailReason"))
)
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev6.setStatus("current")
if mibBuilder.loadTexts:
    ccmPhoneInfoGroupRev6.setDescription("A collection of objects which provide info about all phones within the scope of the local Cisco Unified Communications Manager. It comprises of the Phone and Phone Extension tables.")

ccmNotificationsInfoGroupRev5 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 42)
)
ccmNotificationsInfoGroupRev5.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmCallManagerAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmFailCauseCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailures"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedTime"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedMacAddress"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedAlarmInterval"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhFailedTblLastAddedIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneUpdates"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusPhoneIndex"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTime"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateType"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateAlarmInterv"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateStorePeriod"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdateTableStateId"),
        ("CISCO-CCM-MIB", "ccmPhStatUpdtTblLastAddedIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmMediaResourceType"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListName"),
        ("CISCO-CCM-MIB", "ccmRouteListName"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfL2Status"),
        ("CISCO-CCM-MIB", "ccmMaliciousCallAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledPartyName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledPartyNumber"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledDeviceName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingPartyName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingPartyNumber"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingDeviceName"),
        ("CISCO-CCM-MIB", "ccmMaliCallTime"),
        ("CISCO-CCM-MIB", "ccmQualityReportAlarmEnable"),
        ("CISCO-CCM-MIB", "ccmQualityRprtSourceDevName"),
        ("CISCO-CCM-MIB", "ccmQualityRprtClusterId"),
        ("CISCO-CCM-MIB", "ccmQualityRprtCategory"),
        ("CISCO-CCM-MIB", "ccmQualityRprtReasonCode"),
        ("CISCO-CCM-MIB", "ccmQualityRprtTime"),
        ("CISCO-CCM-MIB", "ccmTLSDevName"),
        ("CISCO-CCM-MIB", "ccmTLSDevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmTLSDevInetAddress"),
        ("CISCO-CCM-MIB", "ccmTLSConnFailTime"),
        ("CISCO-CCM-MIB", "ccmTLSConnectionFailReasonCode"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddressIPv4"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedInetAddressIPv6"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedIPv4Attribute"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedIPv6Attribute"),
        ("CISCO-CCM-MIB", "ccmPhoneFailedRegFailReason"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUnregReason"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusRegFailReason"),
        ("CISCO-CCM-MIB", "ccmGatewayRegFailCauseCode"))
)
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroupRev5.setStatus("current")
if mibBuilder.loadTexts:
    ccmNotificationsInfoGroupRev5.setDescription("A collection of objects which provide info about all the Notifications generated by the CISCO CUCM Agent.")

ccmGatewayInfoGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 43)
)
ccmGatewayInfoGroupRev4.setObjects(
      *(("CISCO-CCM-MIB", "ccmGatewayName"),
        ("CISCO-CCM-MIB", "ccmGatewayDescription"),
        ("CISCO-CCM-MIB", "ccmGatewayStatus"),
        ("CISCO-CCM-MIB", "ccmGatewayDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddressType"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddress"),
        ("CISCO-CCM-MIB", "ccmGatewayTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmGatewayTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmGatewayDChannelStatus"),
        ("CISCO-CCM-MIB", "ccmGatewayDChannelNumber"),
        ("CISCO-CCM-MIB", "ccmGatewayProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmRegisteredGateways"),
        ("CISCO-CCM-MIB", "ccmUnregisteredGateways"),
        ("CISCO-CCM-MIB", "ccmRejectedGateways"),
        ("CISCO-CCM-MIB", "ccmGatewayTableStateId"),
        ("CISCO-CCM-MIB", "ccmGatewayUnregReason"),
        ("CISCO-CCM-MIB", "ccmGatewayRegFailReason"))
)
if mibBuilder.loadTexts:
    ccmGatewayInfoGroupRev4.setStatus("current")
if mibBuilder.loadTexts:
    ccmGatewayInfoGroupRev4.setDescription("A collection of objects which provide info about all Gateways within the scope of the local CallManager. It comprises of the Gateway table.")

ccmMediaDeviceInfoGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 44)
)
ccmMediaDeviceInfoGroupRev4.setObjects(
      *(("CISCO-CCM-MIB", "ccmMediaDeviceName"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceDescription"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceStatus"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmRegisteredMediaDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredMediaDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedMediaDevices"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInetAddressIPv4"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInetAddressIPv6"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceUnregReason"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceRegFailReason"))
)
if mibBuilder.loadTexts:
    ccmMediaDeviceInfoGroupRev4.setStatus("current")
if mibBuilder.loadTexts:
    ccmMediaDeviceInfoGroupRev4.setDescription("A collection of objects which provide info about all Media Devices within the scope of the local Cisco Unified Communications Manager. It comprises of the MediaDevice table.")

ccmCTIDeviceInfoGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 45)
)
ccmCTIDeviceInfoGroupRev4.setObjects(
      *(("CISCO-CCM-MIB", "ccmCTIDeviceName"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDescription"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceStatus"),
        ("CISCO-CCM-MIB", "ccmCTIDevicePoolIndex"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDirNum"),
        ("CISCO-CCM-MIB", "ccmRegisteredCTIDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredCTIDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedCTIDevices"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceTableStateId"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceDirNumTableStateId"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInetAddressIPv4"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInetAddressIPv6"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceUnregReason"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceRegFailReason"))
)
if mibBuilder.loadTexts:
    ccmCTIDeviceInfoGroupRev4.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDeviceInfoGroupRev4.setDescription("A collection of objects which provide info about all CTI Devices within the scope of the local CUCM. It comprises of the ccmCTIDevice and ccmCTIDeviceDirNum tables.")

ccmH323DeviceInfoGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 46)
)
ccmH323DeviceInfoGroupRev3.setObjects(
      *(("CISCO-CCM-MIB", "ccmH323DevName"),
        ("CISCO-CCM-MIB", "ccmH323DevDescription"),
        ("CISCO-CCM-MIB", "ccmH323DevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevCnfgGKInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevCnfgGKInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK1InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK1InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK2InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK2InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK3InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK3InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK4InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK4InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK5InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevAltGK5InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevActGKInetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevActGKInetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevStatus"),
        ("CISCO-CCM-MIB", "ccmH323DevTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmH323DevTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM1InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM1InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM2InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM2InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM3InetAddressType"),
        ("CISCO-CCM-MIB", "ccmH323DevRmtCM3InetAddress"),
        ("CISCO-CCM-MIB", "ccmH323DevProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmH323TableEntries"),
        ("CISCO-CCM-MIB", "ccmH323DevUnregReason"),
        ("CISCO-CCM-MIB", "ccmH323DevRegFailReason"))
)
if mibBuilder.loadTexts:
    ccmH323DeviceInfoGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ccmH323DeviceInfoGroupRev3.setDescription("A collection of objects which provide info about all H323 devices within the scope of the local Cisco Unified Communications Manager. It comprises of the H323Device table.")

ccmVoiceMailDeviceInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 47)
)
ccmVoiceMailDeviceInfoGroupRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmVMailDevName"),
        ("CISCO-CCM-MIB", "ccmVMailDevDescription"),
        ("CISCO-CCM-MIB", "ccmVMailDevStatus"),
        ("CISCO-CCM-MIB", "ccmVMailDevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmVMailDevInetAddress"),
        ("CISCO-CCM-MIB", "ccmVMailDevTimeLastStatusUpdt"),
        ("CISCO-CCM-MIB", "ccmVMailDevTimeLastRegistered"),
        ("CISCO-CCM-MIB", "ccmVMailDevProductTypeIndex"),
        ("CISCO-CCM-MIB", "ccmVMailDevDirNum"),
        ("CISCO-CCM-MIB", "ccmRegisteredVoiceMailDevices"),
        ("CISCO-CCM-MIB", "ccmUnregisteredVoiceMailDevices"),
        ("CISCO-CCM-MIB", "ccmRejectedVoiceMailDevices"),
        ("CISCO-CCM-MIB", "ccmVMailDevUnregReason"),
        ("CISCO-CCM-MIB", "ccmVMailDevRegFailReason"))
)
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceInfoGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ccmVoiceMailDeviceInfoGroupRev2.setDescription("A collection of objects which provide info about all Voice Messaging Devices within the scope of the local CallManager. It comprises of the ccmVoiceMailDevice and ccmVoiceMailDirNum tables.")


# Notification objects

ccmCallManagerFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 1)
)
ccmCallManagerFailed.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmFailCauseCode"))
)
if mibBuilder.loadTexts:
    ccmCallManagerFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmCallManagerFailed.setDescription("This Notification signifies that the CallManager process detects a failure in one of its critical subsystems. It can also be detected from a heartbeat/event monitoring process.")

ccmPhoneFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 2)
)
ccmPhoneFailed.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmPhoneFailures"))
)
if mibBuilder.loadTexts:
    ccmPhoneFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmPhoneFailed.setDescription("This Notification will be generated in the intervals specified in ccmPhoneFailedAlarmInterval if there is at least one entry in the ccmPhoneFailedTable.")

ccmPhoneStatusUpdate = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 3)
)
ccmPhoneStatusUpdate.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmPhoneUpdates"))
)
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdate.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmPhoneStatusUpdate.setDescription("This Notification will be generated in the intervals specified in ccmPhoneStatusUpdateInterv if there is at least one entry in the ccmPhoneStatusUpdateTable.")

ccmGatewayFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 4)
)
ccmGatewayFailed.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmGatewayName"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddressType"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddress"),
        ("CISCO-CCM-MIB", "ccmGatewayFailCauseCode"))
)
if mibBuilder.loadTexts:
    ccmGatewayFailed.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccmGatewayFailed.setDescription("This Notification indicates that at least one gateway has attempted to register or communicate with the CallManager and failed.")

ccmMediaResourceListExhausted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 5)
)
ccmMediaResourceListExhausted.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmMediaResourceType"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListName"))
)
if mibBuilder.loadTexts:
    ccmMediaResourceListExhausted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmMediaResourceListExhausted.setDescription("This Notification indicates that the CallManager has run out a certain specified type of resource.")

ccmRouteListExhausted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 6)
)
ccmRouteListExhausted.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmRouteListName"))
)
if mibBuilder.loadTexts:
    ccmRouteListExhausted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmRouteListExhausted.setDescription("This Notification indicates that the CallManager could not find an available route in the indicated route list.")

ccmGatewayLayer2Change = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 7)
)
ccmGatewayLayer2Change.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmGatewayName"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddressType"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddress"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfIndex"),
        ("CISCO-CCM-MIB", "ccmGatewayPhysIfL2Status"))
)
if mibBuilder.loadTexts:
    ccmGatewayLayer2Change.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmGatewayLayer2Change.setDescription("This Notification is sent when the D-Channel/Layer 2 of an interface in a skinny gateway that has registered with the CallManager changes state.")

ccmMaliciousCall = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 8)
)
ccmMaliciousCall.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledPartyName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledPartyNumber"),
        ("CISCO-CCM-MIB", "ccmMaliCallCalledDeviceName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingPartyName"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingPartyNumber"),
        ("CISCO-CCM-MIB", "ccmMaliCallCallingDeviceName"),
        ("CISCO-CCM-MIB", "ccmMaliCallTime"))
)
if mibBuilder.loadTexts:
    ccmMaliciousCall.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmMaliciousCall.setDescription("This Notification is sent when a user registers a call as malicious with the local call manager.")

ccmQualityReport = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 9)
)
ccmQualityReport.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmQualityRprtSourceDevName"),
        ("CISCO-CCM-MIB", "ccmQualityRprtClusterId"),
        ("CISCO-CCM-MIB", "ccmQualityRprtCategory"),
        ("CISCO-CCM-MIB", "ccmQualityRprtReasonCode"),
        ("CISCO-CCM-MIB", "ccmQualityRprtTime"))
)
if mibBuilder.loadTexts:
    ccmQualityReport.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmQualityReport.setDescription("This Notification is sent when a user reports a quality problem using the Quality Report Tool.")

ccmTLSConnectionFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 10)
)
ccmTLSConnectionFailure.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmTLSDevName"),
        ("CISCO-CCM-MIB", "ccmTLSDevInetAddressType"),
        ("CISCO-CCM-MIB", "ccmTLSDevInetAddress"),
        ("CISCO-CCM-MIB", "ccmTLSConnectionFailReasonCode"),
        ("CISCO-CCM-MIB", "ccmTLSConnFailTime"))
)
if mibBuilder.loadTexts:
    ccmTLSConnectionFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmTLSConnectionFailure.setDescription("This Notification is sent when CallManager fails to open TLS connection for the indicated device.")

ccmGatewayFailedReason = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 2, 0, 11)
)
ccmGatewayFailedReason.setObjects(
      *(("CISCO-CCM-MIB", "ccmAlarmSeverity"),
        ("CISCO-CCM-MIB", "ccmGatewayName"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddressType"),
        ("CISCO-CCM-MIB", "ccmGatewayInetAddress"),
        ("CISCO-CCM-MIB", "ccmGatewayRegFailCauseCode"))
)
if mibBuilder.loadTexts:
    ccmGatewayFailedReason.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmGatewayFailedReason.setDescription("This Notification indicates that at least one gateway has attempted to register or communicate with the CallManager and failed.")


# Notifications groups

ccmNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 11)
)
ccmNotificationsGroup.setObjects(
      *(("CISCO-CCM-MIB", "ccmCallManagerFailed"),
        ("CISCO-CCM-MIB", "ccmPhoneFailed"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdate"),
        ("CISCO-CCM-MIB", "ccmGatewayFailed"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListExhausted"),
        ("CISCO-CCM-MIB", "ccmRouteListExhausted"),
        ("CISCO-CCM-MIB", "ccmGatewayLayer2Change"))
)
if mibBuilder.loadTexts:
    ccmNotificationsGroup.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ccmNotificationsGroup.setDescription("A collection of notifications that are generated by the CUCM Agent.")

ccmNotificationsGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 22)
)
ccmNotificationsGroupRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmCallManagerFailed"),
        ("CISCO-CCM-MIB", "ccmPhoneFailed"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdate"),
        ("CISCO-CCM-MIB", "ccmGatewayFailed"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListExhausted"),
        ("CISCO-CCM-MIB", "ccmRouteListExhausted"),
        ("CISCO-CCM-MIB", "ccmGatewayLayer2Change"),
        ("CISCO-CCM-MIB", "ccmMaliciousCall"),
        ("CISCO-CCM-MIB", "ccmQualityReport"))
)
if mibBuilder.loadTexts:
    ccmNotificationsGroupRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ccmNotificationsGroupRev1.setDescription("A collection of notifications that are generated by the CUCM Agent.")

ccmNotificationsGroupRev2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 33)
)
ccmNotificationsGroupRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmCallManagerFailed"),
        ("CISCO-CCM-MIB", "ccmPhoneFailed"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdate"),
        ("CISCO-CCM-MIB", "ccmGatewayFailed"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListExhausted"),
        ("CISCO-CCM-MIB", "ccmRouteListExhausted"),
        ("CISCO-CCM-MIB", "ccmGatewayLayer2Change"),
        ("CISCO-CCM-MIB", "ccmMaliciousCall"),
        ("CISCO-CCM-MIB", "ccmQualityReport"),
        ("CISCO-CCM-MIB", "ccmTLSConnectionFailure"))
)
if mibBuilder.loadTexts:
    ccmNotificationsGroupRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccmNotificationsGroupRev2.setDescription("A collection of notifications that are generated by the CUCM Agent.")

ccmNotificationsGroupRev3 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 2, 48)
)
ccmNotificationsGroupRev3.setObjects(
      *(("CISCO-CCM-MIB", "ccmCallManagerFailed"),
        ("CISCO-CCM-MIB", "ccmPhoneFailed"),
        ("CISCO-CCM-MIB", "ccmPhoneStatusUpdate"),
        ("CISCO-CCM-MIB", "ccmGatewayFailedReason"),
        ("CISCO-CCM-MIB", "ccmMediaResourceListExhausted"),
        ("CISCO-CCM-MIB", "ccmRouteListExhausted"),
        ("CISCO-CCM-MIB", "ccmGatewayLayer2Change"),
        ("CISCO-CCM-MIB", "ccmMaliciousCall"),
        ("CISCO-CCM-MIB", "ccmQualityReport"),
        ("CISCO-CCM-MIB", "ccmTLSConnectionFailure"))
)
if mibBuilder.loadTexts:
    ccmNotificationsGroupRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmNotificationsGroupRev3.setDescription("A collection of notifications that are generated by the CUCM Agent.")


# Agent capabilities


# Module compliance

ciscoCcmMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 1, 1)
)
ciscoCcmMIBCompliance.setObjects(
      *(("CISCO-CCM-MIB", "ccmInfoGroup"),
        ("CISCO-CCM-MIB", "ccmPhoneInfoGroup"),
        ("CISCO-CCM-MIB", "ccmGatewayInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoCcmMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCcmMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-CCM-MIB.")

ciscoCcmMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 1, 2)
)
ciscoCcmMIBComplianceRev1.setObjects(
      *(("CISCO-CCM-MIB", "ccmInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmPhoneInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmGatewayInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInfoGroup"),
        ("CISCO-CCM-MIB", "ccmGatekeeperInfoGroup"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInfoGroup"),
        ("CISCO-CCM-MIB", "ccmNotificationsInfoGroup"),
        ("CISCO-CCM-MIB", "ccmNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-CCM-MIB.")

ciscoCcmMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 1, 3)
)
ciscoCcmMIBComplianceRev2.setObjects(
      *(("CISCO-CCM-MIB", "ccmInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmPhoneInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmGatewayInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmNotificationsInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmNotificationsGroup"),
        ("CISCO-CCM-MIB", "ccmH323DeviceInfoGroup"),
        ("CISCO-CCM-MIB", "ccmVoiceMailDeviceInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev2.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev2.setDescription("The compliance statement for entities which implement the CISCO-CCM-MIB.")

ciscoCcmMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 1, 4)
)
ciscoCcmMIBComplianceRev3.setObjects(
      *(("CISCO-CCM-MIB", "ccmInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmPhoneInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmGatewayInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmNotificationsInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmNotificationsGroupRev1"),
        ("CISCO-CCM-MIB", "ccmH323DeviceInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmVoiceMailDeviceInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmSIPDeviceInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev3.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev3.setDescription("The compliance statement for entities which implement the CISCO-CCM-MIB.")

ciscoCcmMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 1, 5)
)
ciscoCcmMIBComplianceRev4.setObjects(
      *(("CISCO-CCM-MIB", "ccmInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmPhoneInfoGroupRev4"),
        ("CISCO-CCM-MIB", "ccmGatewayInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmNotificationsInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmNotificationsGroupRev2"),
        ("CISCO-CCM-MIB", "ccmH323DeviceInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmVoiceMailDeviceInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmSIPDeviceInfoGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev4.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev4.setDescription("The compliance statement for entities which implement the CISCO-CCM-MIB.")

ciscoCcmMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 1, 6)
)
ciscoCcmMIBComplianceRev5.setObjects(
      *(("CISCO-CCM-MIB", "ccmInfoGroupRev4"),
        ("CISCO-CCM-MIB", "ccmPhoneInfoGroupRev5"),
        ("CISCO-CCM-MIB", "ccmGatewayInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmNotificationsInfoGroupRev4"),
        ("CISCO-CCM-MIB", "ccmNotificationsGroupRev2"),
        ("CISCO-CCM-MIB", "ccmH323DeviceInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmVoiceMailDeviceInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmSIPDeviceInfoGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev5.setDescription("The compliance statement for entities which implement the CISCO-CCM-MIB.")

ciscoCcmMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 1, 7)
)
ciscoCcmMIBComplianceRev6.setObjects(
      *(("CISCO-CCM-MIB", "ccmInfoGroupRev4"),
        ("CISCO-CCM-MIB", "ccmPhoneInfoGroupRev5"),
        ("CISCO-CCM-MIB", "ccmGatewayInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmNotificationsInfoGroupRev4"),
        ("CISCO-CCM-MIB", "ccmNotificationsGroupRev2"),
        ("CISCO-CCM-MIB", "ccmH323DeviceInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmVoiceMailDeviceInfoGroupRev1"),
        ("CISCO-CCM-MIB", "ccmSIPDeviceInfoGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev6.setDescription("The compliance statement for entities which implement the CISCO CUCM MIB.")

ciscoCcmMIBComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 156, 3, 1, 8)
)
ciscoCcmMIBComplianceRev7.setObjects(
      *(("CISCO-CCM-MIB", "ccmInfoGroupRev4"),
        ("CISCO-CCM-MIB", "ccmPhoneInfoGroupRev6"),
        ("CISCO-CCM-MIB", "ccmGatewayInfoGroupRev4"),
        ("CISCO-CCM-MIB", "ccmMediaDeviceInfoGroupRev4"),
        ("CISCO-CCM-MIB", "ccmCTIDeviceInfoGroupRev4"),
        ("CISCO-CCM-MIB", "ccmNotificationsInfoGroupRev5"),
        ("CISCO-CCM-MIB", "ccmNotificationsGroupRev3"),
        ("CISCO-CCM-MIB", "ccmH323DeviceInfoGroupRev3"),
        ("CISCO-CCM-MIB", "ccmVoiceMailDeviceInfoGroupRev2"),
        ("CISCO-CCM-MIB", "ccmSIPDeviceInfoGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev7.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCcmMIBComplianceRev7.setDescription("The compliance statement for entities which implement the CISCO-CCM-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CCM-MIB",
    **{"CcmIndex": CcmIndex,
       "CcmIndexOrZero": CcmIndexOrZero,
       "CcmDevFailCauseCode": CcmDevFailCauseCode,
       "CcmDevRegFailCauseCode": CcmDevRegFailCauseCode,
       "CcmDevUnregCauseCode": CcmDevUnregCauseCode,
       "CcmDeviceStatus": CcmDeviceStatus,
       "CcmPhoneProtocolType": CcmPhoneProtocolType,
       "CcmDeviceLineStatus": CcmDeviceLineStatus,
       "CcmSIPTransportProtocolType": CcmSIPTransportProtocolType,
       "CcmDeviceProductId": CcmDeviceProductId,
       "ciscoCcmMIB": ciscoCcmMIB,
       "ciscoCcmMIBObjects": ciscoCcmMIBObjects,
       "ccmGeneralInfo": ccmGeneralInfo,
       "ccmGroupTable": ccmGroupTable,
       "ccmGroupEntry": ccmGroupEntry,
       "ccmGroupIndex": ccmGroupIndex,
       "ccmGroupName": ccmGroupName,
       "ccmGroupTftpDefault": ccmGroupTftpDefault,
       "ccmTable": ccmTable,
       "ccmEntry": ccmEntry,
       "ccmIndex": ccmIndex,
       "ccmName": ccmName,
       "ccmDescription": ccmDescription,
       "ccmVersion": ccmVersion,
       "ccmStatus": ccmStatus,
       "ccmInetAddressType": ccmInetAddressType,
       "ccmInetAddress": ccmInetAddress,
       "ccmClusterId": ccmClusterId,
       "ccmInetAddress2Type": ccmInetAddress2Type,
       "ccmInetAddress2": ccmInetAddress2,
       "ccmGroupMappingTable": ccmGroupMappingTable,
       "ccmGroupMappingEntry": ccmGroupMappingEntry,
       "ccmCMGroupMappingCMPriority": ccmCMGroupMappingCMPriority,
       "ccmRegionTable": ccmRegionTable,
       "ccmRegionEntry": ccmRegionEntry,
       "ccmRegionIndex": ccmRegionIndex,
       "ccmRegionName": ccmRegionName,
       "ccmRegionPairTable": ccmRegionPairTable,
       "ccmRegionPairEntry": ccmRegionPairEntry,
       "ccmRegionSrcIndex": ccmRegionSrcIndex,
       "ccmRegionDestIndex": ccmRegionDestIndex,
       "ccmRegionAvailableBandWidth": ccmRegionAvailableBandWidth,
       "ccmTimeZoneTable": ccmTimeZoneTable,
       "ccmTimeZoneEntry": ccmTimeZoneEntry,
       "ccmTimeZoneIndex": ccmTimeZoneIndex,
       "ccmTimeZoneName": ccmTimeZoneName,
       "ccmTimeZoneOffset": ccmTimeZoneOffset,
       "ccmTimeZoneOffsetHours": ccmTimeZoneOffsetHours,
       "ccmTimeZoneOffsetMinutes": ccmTimeZoneOffsetMinutes,
       "ccmDevicePoolTable": ccmDevicePoolTable,
       "ccmDevicePoolEntry": ccmDevicePoolEntry,
       "ccmDevicePoolIndex": ccmDevicePoolIndex,
       "ccmDevicePoolName": ccmDevicePoolName,
       "ccmDevicePoolRegionIndex": ccmDevicePoolRegionIndex,
       "ccmDevicePoolTimeZoneIndex": ccmDevicePoolTimeZoneIndex,
       "ccmDevicePoolGroupIndex": ccmDevicePoolGroupIndex,
       "ccmProductTypeTable": ccmProductTypeTable,
       "ccmProductTypeEntry": ccmProductTypeEntry,
       "ccmProductTypeIndex": ccmProductTypeIndex,
       "ccmProductType": ccmProductType,
       "ccmProductName": ccmProductName,
       "ccmProductCategory": ccmProductCategory,
       "ccmPhoneInfo": ccmPhoneInfo,
       "ccmPhoneTable": ccmPhoneTable,
       "ccmPhoneEntry": ccmPhoneEntry,
       "ccmPhoneIndex": ccmPhoneIndex,
       "ccmPhonePhysicalAddress": ccmPhonePhysicalAddress,
       "ccmPhoneType": ccmPhoneType,
       "ccmPhoneDescription": ccmPhoneDescription,
       "ccmPhoneUserName": ccmPhoneUserName,
       "ccmPhoneIpAddress": ccmPhoneIpAddress,
       "ccmPhoneStatus": ccmPhoneStatus,
       "ccmPhoneTimeLastRegistered": ccmPhoneTimeLastRegistered,
       "ccmPhoneE911Location": ccmPhoneE911Location,
       "ccmPhoneLoadID": ccmPhoneLoadID,
       "ccmPhoneLastError": ccmPhoneLastError,
       "ccmPhoneTimeLastError": ccmPhoneTimeLastError,
       "ccmPhoneDevicePoolIndex": ccmPhoneDevicePoolIndex,
       "ccmPhoneInetAddressType": ccmPhoneInetAddressType,
       "ccmPhoneInetAddress": ccmPhoneInetAddress,
       "ccmPhoneStatusReason": ccmPhoneStatusReason,
       "ccmPhoneTimeLastStatusUpdt": ccmPhoneTimeLastStatusUpdt,
       "ccmPhoneProductTypeIndex": ccmPhoneProductTypeIndex,
       "ccmPhoneProtocol": ccmPhoneProtocol,
       "ccmPhoneName": ccmPhoneName,
       "ccmPhoneInetAddressIPv4": ccmPhoneInetAddressIPv4,
       "ccmPhoneInetAddressIPv6": ccmPhoneInetAddressIPv6,
       "ccmPhoneIPv4Attribute": ccmPhoneIPv4Attribute,
       "ccmPhoneIPv6Attribute": ccmPhoneIPv6Attribute,
       "ccmPhoneActiveLoadID": ccmPhoneActiveLoadID,
       "ccmPhoneUnregReason": ccmPhoneUnregReason,
       "ccmPhoneRegFailReason": ccmPhoneRegFailReason,
       "ccmPhoneExtensionTable": ccmPhoneExtensionTable,
       "ccmPhoneExtensionEntry": ccmPhoneExtensionEntry,
       "ccmPhoneExtensionIndex": ccmPhoneExtensionIndex,
       "ccmPhoneExtension": ccmPhoneExtension,
       "ccmPhoneExtensionIpAddress": ccmPhoneExtensionIpAddress,
       "ccmPhoneExtensionMultiLines": ccmPhoneExtensionMultiLines,
       "ccmPhoneExtensionInetAddressType": ccmPhoneExtensionInetAddressType,
       "ccmPhoneExtensionInetAddress": ccmPhoneExtensionInetAddress,
       "ccmPhoneFailedTable": ccmPhoneFailedTable,
       "ccmPhoneFailedEntry": ccmPhoneFailedEntry,
       "ccmPhoneFailedIndex": ccmPhoneFailedIndex,
       "ccmPhoneFailedTime": ccmPhoneFailedTime,
       "ccmPhoneFailedName": ccmPhoneFailedName,
       "ccmPhoneFailedInetAddressType": ccmPhoneFailedInetAddressType,
       "ccmPhoneFailedInetAddress": ccmPhoneFailedInetAddress,
       "ccmPhoneFailCauseCode": ccmPhoneFailCauseCode,
       "ccmPhoneFailedMacAddress": ccmPhoneFailedMacAddress,
       "ccmPhoneFailedInetAddressIPv4": ccmPhoneFailedInetAddressIPv4,
       "ccmPhoneFailedInetAddressIPv6": ccmPhoneFailedInetAddressIPv6,
       "ccmPhoneFailedIPv4Attribute": ccmPhoneFailedIPv4Attribute,
       "ccmPhoneFailedIPv6Attribute": ccmPhoneFailedIPv6Attribute,
       "ccmPhoneFailedRegFailReason": ccmPhoneFailedRegFailReason,
       "ccmPhoneStatusUpdateTable": ccmPhoneStatusUpdateTable,
       "ccmPhoneStatusUpdateEntry": ccmPhoneStatusUpdateEntry,
       "ccmPhoneStatusUpdateIndex": ccmPhoneStatusUpdateIndex,
       "ccmPhoneStatusPhoneIndex": ccmPhoneStatusPhoneIndex,
       "ccmPhoneStatusUpdateTime": ccmPhoneStatusUpdateTime,
       "ccmPhoneStatusUpdateType": ccmPhoneStatusUpdateType,
       "ccmPhoneStatusUpdateReason": ccmPhoneStatusUpdateReason,
       "ccmPhoneStatusUnregReason": ccmPhoneStatusUnregReason,
       "ccmPhoneStatusRegFailReason": ccmPhoneStatusRegFailReason,
       "ccmPhoneExtnTable": ccmPhoneExtnTable,
       "ccmPhoneExtnEntry": ccmPhoneExtnEntry,
       "ccmPhoneExtnIndex": ccmPhoneExtnIndex,
       "ccmPhoneExtn": ccmPhoneExtn,
       "ccmPhoneExtnMultiLines": ccmPhoneExtnMultiLines,
       "ccmPhoneExtnInetAddressType": ccmPhoneExtnInetAddressType,
       "ccmPhoneExtnInetAddress": ccmPhoneExtnInetAddress,
       "ccmPhoneExtnStatus": ccmPhoneExtnStatus,
       "ccmGatewayInfo": ccmGatewayInfo,
       "ccmGatewayTable": ccmGatewayTable,
       "ccmGatewayEntry": ccmGatewayEntry,
       "ccmGatewayIndex": ccmGatewayIndex,
       "ccmGatewayName": ccmGatewayName,
       "ccmGatewayType": ccmGatewayType,
       "ccmGatewayDescription": ccmGatewayDescription,
       "ccmGatewayStatus": ccmGatewayStatus,
       "ccmGatewayDevicePoolIndex": ccmGatewayDevicePoolIndex,
       "ccmGatewayInetAddressType": ccmGatewayInetAddressType,
       "ccmGatewayInetAddress": ccmGatewayInetAddress,
       "ccmGatewayProductId": ccmGatewayProductId,
       "ccmGatewayStatusReason": ccmGatewayStatusReason,
       "ccmGatewayTimeLastStatusUpdt": ccmGatewayTimeLastStatusUpdt,
       "ccmGatewayTimeLastRegistered": ccmGatewayTimeLastRegistered,
       "ccmGatewayDChannelStatus": ccmGatewayDChannelStatus,
       "ccmGatewayDChannelNumber": ccmGatewayDChannelNumber,
       "ccmGatewayProductTypeIndex": ccmGatewayProductTypeIndex,
       "ccmGatewayUnregReason": ccmGatewayUnregReason,
       "ccmGatewayRegFailReason": ccmGatewayRegFailReason,
       "ccmGatewayTrunkInfo": ccmGatewayTrunkInfo,
       "ccmGatewayTrunkTable": ccmGatewayTrunkTable,
       "ccmGatewayTrunkEntry": ccmGatewayTrunkEntry,
       "ccmGatewayTrunkIndex": ccmGatewayTrunkIndex,
       "ccmGatewayTrunkType": ccmGatewayTrunkType,
       "ccmGatewayTrunkName": ccmGatewayTrunkName,
       "ccmTrunkGatewayIndex": ccmTrunkGatewayIndex,
       "ccmGatewayTrunkStatus": ccmGatewayTrunkStatus,
       "ccmGlobalInfo": ccmGlobalInfo,
       "ccmActivePhones": ccmActivePhones,
       "ccmInActivePhones": ccmInActivePhones,
       "ccmActiveGateways": ccmActiveGateways,
       "ccmInActiveGateways": ccmInActiveGateways,
       "ccmRegisteredPhones": ccmRegisteredPhones,
       "ccmUnregisteredPhones": ccmUnregisteredPhones,
       "ccmRejectedPhones": ccmRejectedPhones,
       "ccmRegisteredGateways": ccmRegisteredGateways,
       "ccmUnregisteredGateways": ccmUnregisteredGateways,
       "ccmRejectedGateways": ccmRejectedGateways,
       "ccmRegisteredMediaDevices": ccmRegisteredMediaDevices,
       "ccmUnregisteredMediaDevices": ccmUnregisteredMediaDevices,
       "ccmRejectedMediaDevices": ccmRejectedMediaDevices,
       "ccmRegisteredCTIDevices": ccmRegisteredCTIDevices,
       "ccmUnregisteredCTIDevices": ccmUnregisteredCTIDevices,
       "ccmRejectedCTIDevices": ccmRejectedCTIDevices,
       "ccmRegisteredVoiceMailDevices": ccmRegisteredVoiceMailDevices,
       "ccmUnregisteredVoiceMailDevices": ccmUnregisteredVoiceMailDevices,
       "ccmRejectedVoiceMailDevices": ccmRejectedVoiceMailDevices,
       "ccmCallManagerStartTime": ccmCallManagerStartTime,
       "ccmPhoneTableStateId": ccmPhoneTableStateId,
       "ccmPhoneExtensionTableStateId": ccmPhoneExtensionTableStateId,
       "ccmPhoneStatusUpdateTableStateId": ccmPhoneStatusUpdateTableStateId,
       "ccmGatewayTableStateId": ccmGatewayTableStateId,
       "ccmCTIDeviceTableStateId": ccmCTIDeviceTableStateId,
       "ccmCTIDeviceDirNumTableStateId": ccmCTIDeviceDirNumTableStateId,
       "ccmPhStatUpdtTblLastAddedIndex": ccmPhStatUpdtTblLastAddedIndex,
       "ccmPhFailedTblLastAddedIndex": ccmPhFailedTblLastAddedIndex,
       "ccmSystemVersion": ccmSystemVersion,
       "ccmInstallationId": ccmInstallationId,
       "ccmPartiallyRegisteredPhones": ccmPartiallyRegisteredPhones,
       "ccmH323TableEntries": ccmH323TableEntries,
       "ccmSIPTableEntries": ccmSIPTableEntries,
       "ccmMediaDeviceInfo": ccmMediaDeviceInfo,
       "ccmMediaDeviceTable": ccmMediaDeviceTable,
       "ccmMediaDeviceEntry": ccmMediaDeviceEntry,
       "ccmMediaDeviceIndex": ccmMediaDeviceIndex,
       "ccmMediaDeviceName": ccmMediaDeviceName,
       "ccmMediaDeviceType": ccmMediaDeviceType,
       "ccmMediaDeviceDescription": ccmMediaDeviceDescription,
       "ccmMediaDeviceStatus": ccmMediaDeviceStatus,
       "ccmMediaDeviceDevicePoolIndex": ccmMediaDeviceDevicePoolIndex,
       "ccmMediaDeviceInetAddressType": ccmMediaDeviceInetAddressType,
       "ccmMediaDeviceInetAddress": ccmMediaDeviceInetAddress,
       "ccmMediaDeviceStatusReason": ccmMediaDeviceStatusReason,
       "ccmMediaDeviceTimeLastStatusUpdt": ccmMediaDeviceTimeLastStatusUpdt,
       "ccmMediaDeviceTimeLastRegistered": ccmMediaDeviceTimeLastRegistered,
       "ccmMediaDeviceProductTypeIndex": ccmMediaDeviceProductTypeIndex,
       "ccmMediaDeviceInetAddressIPv4": ccmMediaDeviceInetAddressIPv4,
       "ccmMediaDeviceInetAddressIPv6": ccmMediaDeviceInetAddressIPv6,
       "ccmMediaDeviceUnregReason": ccmMediaDeviceUnregReason,
       "ccmMediaDeviceRegFailReason": ccmMediaDeviceRegFailReason,
       "ccmGatekeeperInfo": ccmGatekeeperInfo,
       "ccmGatekeeperTable": ccmGatekeeperTable,
       "ccmGatekeeperEntry": ccmGatekeeperEntry,
       "ccmGatekeeperIndex": ccmGatekeeperIndex,
       "ccmGatekeeperName": ccmGatekeeperName,
       "ccmGatekeeperType": ccmGatekeeperType,
       "ccmGatekeeperDescription": ccmGatekeeperDescription,
       "ccmGatekeeperStatus": ccmGatekeeperStatus,
       "ccmGatekeeperDevicePoolIndex": ccmGatekeeperDevicePoolIndex,
       "ccmGatekeeperInetAddressType": ccmGatekeeperInetAddressType,
       "ccmGatekeeperInetAddress": ccmGatekeeperInetAddress,
       "ccmCTIDeviceInfo": ccmCTIDeviceInfo,
       "ccmCTIDeviceTable": ccmCTIDeviceTable,
       "ccmCTIDeviceEntry": ccmCTIDeviceEntry,
       "ccmCTIDeviceIndex": ccmCTIDeviceIndex,
       "ccmCTIDeviceName": ccmCTIDeviceName,
       "ccmCTIDeviceType": ccmCTIDeviceType,
       "ccmCTIDeviceDescription": ccmCTIDeviceDescription,
       "ccmCTIDeviceStatus": ccmCTIDeviceStatus,
       "ccmCTIDevicePoolIndex": ccmCTIDevicePoolIndex,
       "ccmCTIDeviceInetAddressType": ccmCTIDeviceInetAddressType,
       "ccmCTIDeviceInetAddress": ccmCTIDeviceInetAddress,
       "ccmCTIDeviceAppInfo": ccmCTIDeviceAppInfo,
       "ccmCTIDeviceStatusReason": ccmCTIDeviceStatusReason,
       "ccmCTIDeviceTimeLastStatusUpdt": ccmCTIDeviceTimeLastStatusUpdt,
       "ccmCTIDeviceTimeLastRegistered": ccmCTIDeviceTimeLastRegistered,
       "ccmCTIDeviceProductTypeIndex": ccmCTIDeviceProductTypeIndex,
       "ccmCTIDeviceInetAddressIPv4": ccmCTIDeviceInetAddressIPv4,
       "ccmCTIDeviceInetAddressIPv6": ccmCTIDeviceInetAddressIPv6,
       "ccmCTIDeviceUnregReason": ccmCTIDeviceUnregReason,
       "ccmCTIDeviceRegFailReason": ccmCTIDeviceRegFailReason,
       "ccmCTIDeviceDirNumTable": ccmCTIDeviceDirNumTable,
       "ccmCTIDeviceDirNumEntry": ccmCTIDeviceDirNumEntry,
       "ccmCTIDeviceDirNumIndex": ccmCTIDeviceDirNumIndex,
       "ccmCTIDeviceDirNum": ccmCTIDeviceDirNum,
       "ccmAlarmConfigInfo": ccmAlarmConfigInfo,
       "ccmCallManagerAlarmEnable": ccmCallManagerAlarmEnable,
       "ccmPhoneFailedAlarmInterval": ccmPhoneFailedAlarmInterval,
       "ccmPhoneFailedStorePeriod": ccmPhoneFailedStorePeriod,
       "ccmPhoneStatusUpdateAlarmInterv": ccmPhoneStatusUpdateAlarmInterv,
       "ccmPhoneStatusUpdateStorePeriod": ccmPhoneStatusUpdateStorePeriod,
       "ccmGatewayAlarmEnable": ccmGatewayAlarmEnable,
       "ccmMaliciousCallAlarmEnable": ccmMaliciousCallAlarmEnable,
       "ccmNotificationsInfo": ccmNotificationsInfo,
       "ccmAlarmSeverity": ccmAlarmSeverity,
       "ccmFailCauseCode": ccmFailCauseCode,
       "ccmPhoneFailures": ccmPhoneFailures,
       "ccmPhoneUpdates": ccmPhoneUpdates,
       "ccmGatewayFailCauseCode": ccmGatewayFailCauseCode,
       "ccmMediaResourceType": ccmMediaResourceType,
       "ccmMediaResourceListName": ccmMediaResourceListName,
       "ccmRouteListName": ccmRouteListName,
       "ccmGatewayPhysIfIndex": ccmGatewayPhysIfIndex,
       "ccmGatewayPhysIfL2Status": ccmGatewayPhysIfL2Status,
       "ccmMaliCallCalledPartyName": ccmMaliCallCalledPartyName,
       "ccmMaliCallCalledPartyNumber": ccmMaliCallCalledPartyNumber,
       "ccmMaliCallCalledDeviceName": ccmMaliCallCalledDeviceName,
       "ccmMaliCallCallingPartyName": ccmMaliCallCallingPartyName,
       "ccmMaliCallCallingPartyNumber": ccmMaliCallCallingPartyNumber,
       "ccmMaliCallCallingDeviceName": ccmMaliCallCallingDeviceName,
       "ccmMaliCallTime": ccmMaliCallTime,
       "ccmQualityRprtSourceDevName": ccmQualityRprtSourceDevName,
       "ccmQualityRprtClusterId": ccmQualityRprtClusterId,
       "ccmQualityRprtCategory": ccmQualityRprtCategory,
       "ccmQualityRprtReasonCode": ccmQualityRprtReasonCode,
       "ccmQualityRprtTime": ccmQualityRprtTime,
       "ccmTLSDevName": ccmTLSDevName,
       "ccmTLSDevInetAddressType": ccmTLSDevInetAddressType,
       "ccmTLSDevInetAddress": ccmTLSDevInetAddress,
       "ccmTLSConnFailTime": ccmTLSConnFailTime,
       "ccmTLSConnectionFailReasonCode": ccmTLSConnectionFailReasonCode,
       "ccmGatewayRegFailCauseCode": ccmGatewayRegFailCauseCode,
       "ccmH323DeviceInfo": ccmH323DeviceInfo,
       "ccmH323DeviceTable": ccmH323DeviceTable,
       "ccmH323DeviceEntry": ccmH323DeviceEntry,
       "ccmH323DevIndex": ccmH323DevIndex,
       "ccmH323DevName": ccmH323DevName,
       "ccmH323DevProductId": ccmH323DevProductId,
       "ccmH323DevDescription": ccmH323DevDescription,
       "ccmH323DevInetAddressType": ccmH323DevInetAddressType,
       "ccmH323DevInetAddress": ccmH323DevInetAddress,
       "ccmH323DevCnfgGKInetAddressType": ccmH323DevCnfgGKInetAddressType,
       "ccmH323DevCnfgGKInetAddress": ccmH323DevCnfgGKInetAddress,
       "ccmH323DevAltGK1InetAddressType": ccmH323DevAltGK1InetAddressType,
       "ccmH323DevAltGK1InetAddress": ccmH323DevAltGK1InetAddress,
       "ccmH323DevAltGK2InetAddressType": ccmH323DevAltGK2InetAddressType,
       "ccmH323DevAltGK2InetAddress": ccmH323DevAltGK2InetAddress,
       "ccmH323DevAltGK3InetAddressType": ccmH323DevAltGK3InetAddressType,
       "ccmH323DevAltGK3InetAddress": ccmH323DevAltGK3InetAddress,
       "ccmH323DevAltGK4InetAddressType": ccmH323DevAltGK4InetAddressType,
       "ccmH323DevAltGK4InetAddress": ccmH323DevAltGK4InetAddress,
       "ccmH323DevAltGK5InetAddressType": ccmH323DevAltGK5InetAddressType,
       "ccmH323DevAltGK5InetAddress": ccmH323DevAltGK5InetAddress,
       "ccmH323DevActGKInetAddressType": ccmH323DevActGKInetAddressType,
       "ccmH323DevActGKInetAddress": ccmH323DevActGKInetAddress,
       "ccmH323DevStatus": ccmH323DevStatus,
       "ccmH323DevStatusReason": ccmH323DevStatusReason,
       "ccmH323DevTimeLastStatusUpdt": ccmH323DevTimeLastStatusUpdt,
       "ccmH323DevTimeLastRegistered": ccmH323DevTimeLastRegistered,
       "ccmH323DevRmtCM1InetAddressType": ccmH323DevRmtCM1InetAddressType,
       "ccmH323DevRmtCM1InetAddress": ccmH323DevRmtCM1InetAddress,
       "ccmH323DevRmtCM2InetAddressType": ccmH323DevRmtCM2InetAddressType,
       "ccmH323DevRmtCM2InetAddress": ccmH323DevRmtCM2InetAddress,
       "ccmH323DevRmtCM3InetAddressType": ccmH323DevRmtCM3InetAddressType,
       "ccmH323DevRmtCM3InetAddress": ccmH323DevRmtCM3InetAddress,
       "ccmH323DevProductTypeIndex": ccmH323DevProductTypeIndex,
       "ccmH323DevUnregReason": ccmH323DevUnregReason,
       "ccmH323DevRegFailReason": ccmH323DevRegFailReason,
       "ccmVoiceMailDeviceInfo": ccmVoiceMailDeviceInfo,
       "ccmVoiceMailDeviceTable": ccmVoiceMailDeviceTable,
       "ccmVoiceMailDeviceEntry": ccmVoiceMailDeviceEntry,
       "ccmVMailDevIndex": ccmVMailDevIndex,
       "ccmVMailDevName": ccmVMailDevName,
       "ccmVMailDevProductId": ccmVMailDevProductId,
       "ccmVMailDevDescription": ccmVMailDevDescription,
       "ccmVMailDevStatus": ccmVMailDevStatus,
       "ccmVMailDevInetAddressType": ccmVMailDevInetAddressType,
       "ccmVMailDevInetAddress": ccmVMailDevInetAddress,
       "ccmVMailDevStatusReason": ccmVMailDevStatusReason,
       "ccmVMailDevTimeLastStatusUpdt": ccmVMailDevTimeLastStatusUpdt,
       "ccmVMailDevTimeLastRegistered": ccmVMailDevTimeLastRegistered,
       "ccmVMailDevProductTypeIndex": ccmVMailDevProductTypeIndex,
       "ccmVMailDevUnregReason": ccmVMailDevUnregReason,
       "ccmVMailDevRegFailReason": ccmVMailDevRegFailReason,
       "ccmVoiceMailDeviceDirNumTable": ccmVoiceMailDeviceDirNumTable,
       "ccmVoiceMailDeviceDirNumEntry": ccmVoiceMailDeviceDirNumEntry,
       "ccmVMailDevDirNumIndex": ccmVMailDevDirNumIndex,
       "ccmVMailDevDirNum": ccmVMailDevDirNum,
       "ccmQualityReportAlarmConfigInfo": ccmQualityReportAlarmConfigInfo,
       "ccmQualityReportAlarmEnable": ccmQualityReportAlarmEnable,
       "ccmSIPDeviceInfo": ccmSIPDeviceInfo,
       "ccmSIPDeviceTable": ccmSIPDeviceTable,
       "ccmSIPDeviceEntry": ccmSIPDeviceEntry,
       "ccmSIPDevIndex": ccmSIPDevIndex,
       "ccmSIPDevName": ccmSIPDevName,
       "ccmSIPDevProductTypeIndex": ccmSIPDevProductTypeIndex,
       "ccmSIPDevDescription": ccmSIPDevDescription,
       "ccmSIPDevInetAddressType": ccmSIPDevInetAddressType,
       "ccmSIPDevInetAddress": ccmSIPDevInetAddress,
       "ccmSIPInTransportProtocolType": ccmSIPInTransportProtocolType,
       "ccmSIPInPortNumber": ccmSIPInPortNumber,
       "ccmSIPOutTransportProtocolType": ccmSIPOutTransportProtocolType,
       "ccmSIPOutPortNumber": ccmSIPOutPortNumber,
       "ccmSIPDevInetAddressIPv4": ccmSIPDevInetAddressIPv4,
       "ccmSIPDevInetAddressIPv6": ccmSIPDevInetAddressIPv6,
       "ccmMIBNotificationPrefix": ccmMIBNotificationPrefix,
       "ccmMIBNotifications": ccmMIBNotifications,
       "ccmCallManagerFailed": ccmCallManagerFailed,
       "ccmPhoneFailed": ccmPhoneFailed,
       "ccmPhoneStatusUpdate": ccmPhoneStatusUpdate,
       "ccmGatewayFailed": ccmGatewayFailed,
       "ccmMediaResourceListExhausted": ccmMediaResourceListExhausted,
       "ccmRouteListExhausted": ccmRouteListExhausted,
       "ccmGatewayLayer2Change": ccmGatewayLayer2Change,
       "ccmMaliciousCall": ccmMaliciousCall,
       "ccmQualityReport": ccmQualityReport,
       "ccmTLSConnectionFailure": ccmTLSConnectionFailure,
       "ccmGatewayFailedReason": ccmGatewayFailedReason,
       "ciscoCcmMIBConformance": ciscoCcmMIBConformance,
       "ciscoCcmMIBCompliances": ciscoCcmMIBCompliances,
       "ciscoCcmMIBCompliance": ciscoCcmMIBCompliance,
       "ciscoCcmMIBComplianceRev1": ciscoCcmMIBComplianceRev1,
       "ciscoCcmMIBComplianceRev2": ciscoCcmMIBComplianceRev2,
       "ciscoCcmMIBComplianceRev3": ciscoCcmMIBComplianceRev3,
       "ciscoCcmMIBComplianceRev4": ciscoCcmMIBComplianceRev4,
       "ciscoCcmMIBComplianceRev5": ciscoCcmMIBComplianceRev5,
       "ciscoCcmMIBComplianceRev6": ciscoCcmMIBComplianceRev6,
       "ciscoCcmMIBComplianceRev7": ciscoCcmMIBComplianceRev7,
       "ciscoCcmMIBGroups": ciscoCcmMIBGroups,
       "ccmInfoGroup": ccmInfoGroup,
       "ccmPhoneInfoGroup": ccmPhoneInfoGroup,
       "ccmGatewayInfoGroup": ccmGatewayInfoGroup,
       "ccmInfoGroupRev1": ccmInfoGroupRev1,
       "ccmPhoneInfoGroupRev1": ccmPhoneInfoGroupRev1,
       "ccmGatewayInfoGroupRev1": ccmGatewayInfoGroupRev1,
       "ccmMediaDeviceInfoGroup": ccmMediaDeviceInfoGroup,
       "ccmGatekeeperInfoGroup": ccmGatekeeperInfoGroup,
       "ccmCTIDeviceInfoGroup": ccmCTIDeviceInfoGroup,
       "ccmNotificationsInfoGroup": ccmNotificationsInfoGroup,
       "ccmNotificationsGroup": ccmNotificationsGroup,
       "ccmInfoGroupRev2": ccmInfoGroupRev2,
       "ccmPhoneInfoGroupRev2": ccmPhoneInfoGroupRev2,
       "ccmGatewayInfoGroupRev2": ccmGatewayInfoGroupRev2,
       "ccmMediaDeviceInfoGroupRev1": ccmMediaDeviceInfoGroupRev1,
       "ccmCTIDeviceInfoGroupRev1": ccmCTIDeviceInfoGroupRev1,
       "ccmH323DeviceInfoGroup": ccmH323DeviceInfoGroup,
       "ccmVoiceMailDeviceInfoGroup": ccmVoiceMailDeviceInfoGroup,
       "ccmNotificationsInfoGroupRev1": ccmNotificationsInfoGroupRev1,
       "ccmInfoGroupRev3": ccmInfoGroupRev3,
       "ccmNotificationsInfoGroupRev2": ccmNotificationsInfoGroupRev2,
       "ccmNotificationsGroupRev1": ccmNotificationsGroupRev1,
       "ccmSIPDeviceInfoGroup": ccmSIPDeviceInfoGroup,
       "ccmPhoneInfoGroupRev3": ccmPhoneInfoGroupRev3,
       "ccmGatewayInfoGroupRev3": ccmGatewayInfoGroupRev3,
       "ccmMediaDeviceInfoGroupRev2": ccmMediaDeviceInfoGroupRev2,
       "ccmCTIDeviceInfoGroupRev2": ccmCTIDeviceInfoGroupRev2,
       "ccmH323DeviceInfoGroupRev1": ccmH323DeviceInfoGroupRev1,
       "ccmVoiceMailDeviceInfoGroupRev1": ccmVoiceMailDeviceInfoGroupRev1,
       "ccmPhoneInfoGroupRev4": ccmPhoneInfoGroupRev4,
       "ccmSIPDeviceInfoGroupRev1": ccmSIPDeviceInfoGroupRev1,
       "ccmNotificationsInfoGroupRev3": ccmNotificationsInfoGroupRev3,
       "ccmNotificationsGroupRev2": ccmNotificationsGroupRev2,
       "ccmInfoGroupRev4": ccmInfoGroupRev4,
       "ccmPhoneInfoGroupRev5": ccmPhoneInfoGroupRev5,
       "ccmMediaDeviceInfoGroupRev3": ccmMediaDeviceInfoGroupRev3,
       "ccmSIPDeviceInfoGroupRev2": ccmSIPDeviceInfoGroupRev2,
       "ccmNotificationsInfoGroupRev4": ccmNotificationsInfoGroupRev4,
       "ccmH323DeviceInfoGroupRev2": ccmH323DeviceInfoGroupRev2,
       "ccmCTIDeviceInfoGroupRev3": ccmCTIDeviceInfoGroupRev3,
       "ccmPhoneInfoGroupRev6": ccmPhoneInfoGroupRev6,
       "ccmNotificationsInfoGroupRev5": ccmNotificationsInfoGroupRev5,
       "ccmGatewayInfoGroupRev4": ccmGatewayInfoGroupRev4,
       "ccmMediaDeviceInfoGroupRev4": ccmMediaDeviceInfoGroupRev4,
       "ccmCTIDeviceInfoGroupRev4": ccmCTIDeviceInfoGroupRev4,
       "ccmH323DeviceInfoGroupRev3": ccmH323DeviceInfoGroupRev3,
       "ccmVoiceMailDeviceInfoGroupRev2": ccmVoiceMailDeviceInfoGroupRev2,
       "ccmNotificationsGroupRev3": ccmNotificationsGroupRev3}
)
