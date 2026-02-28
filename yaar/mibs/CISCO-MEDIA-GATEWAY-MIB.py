# SNMP MIB module (CISCO-MEDIA-GATEWAY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MEDIA-GATEWAY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:30 2026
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

(CiscoPort,
 EntPhysicalIndexOrZero) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPort",
    "EntPhysicalIndexOrZero")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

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
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoMediaGatewayMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 324)
)
if mibBuilder.loadTexts:
    ciscoMediaGatewayMIB.setRevisions(
        ("2009-02-25 00:00",
         "2006-06-15 00:00",
         "2005-09-01 00:00",
         "2004-11-19 00:00",
         "2004-07-30 00:00",
         "2003-04-07 00:00")
    )
if mibBuilder.loadTexts:
    ciscoMediaGatewayMIB.setLastUpdated("200902250000Z")
if mibBuilder.loadTexts:
    ciscoMediaGatewayMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMediaGatewayMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice-gateway@cisco.com")
if mibBuilder.loadTexts:
    ciscoMediaGatewayMIB.setDescription("The MIB module for managing Trunk Media Gateway. A Media Gateway is a network element that provides conversion between the audio signals carried on telephone circuits and data packets carried over the Internet or over other packet data networks. Trunk Media Gateway interface is between the telephone network and a Voice over IP/ATM network. The interface on a Trunk Gateway terminates a trunk connected to PSTN switch (e.g., Class 5, Class 4, etc.). Media Gateways use a call control architecture where the call control 'intelligence' is outside the gateways and handled by external call control elements, called Media Gateway Controllers (MGCs). The MGCs or Call Agents, synchronize with each other to send coherent commands to the gateways under their control. MGCs use master/slave protocols to command the gateways under their control. Examples of these protocols are: * Simple Gateway Control Protocol * Media Gateway Control Protocol * Megaco (H.248) * Simple Resource Control Protocol To connect MG to MGCs using these control protocols through an IP/UDP Ports which must be configured. To resolve IP Addresses, DNS name services may be used. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CGwServiceState(TextualConvention, Integer32):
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
        *(("inService", 1),
          ("forcedOutOfService", 2),
          ("gracefulOutOfService", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the service state of media gateway. The possible service states are: inService: Gateway is ready to provide service. In this state, Gateway will respond to connection control requests, send autonomous messages to the call agent as applicable, etc. forcedOutOfService: Gateway is in Out-Of-Service State. All calls destroyed on the GW. A Service Change message with FORCED method is sent to CA. No new connections are allowed. gracefulOutOfService: Gateway is in Out-Of-Service State. All existing calls will not be affected. A Service Change message with GRACEFUL method is sent to CA. No new connections are allowed."


class CGwAdminState(TextualConvention, Integer32):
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
        *(("inService", 1),
          ("forcedOutOfService", 2),
          ("gracefulOutOfService", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the administrative state of media gateway. The possible administrative states are as follows: inService: Gateway would be restored to in-service status and a ServiceChange with method RESTART message will be sent to Call Agent forcefulOutOfService: Gateway would be in Out-Of-Service State Any existing connections on the GW will be deleted. A ServiceChange with method FORCED message will be sent to call agent. New connections would be blocked. gracefulOutOfService: Gateway would be in in Out-Of-Service State Any existing connections on the GW will not be affected. A ServiceChange with method GRACEFUL message will be sent to call agent. New connections would be blocked."


class GatewayLifNumber(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "An index that uniquely identifies a LIF (Logical Interface) in the media gateway. LIF is a logical interface which groups TDM(DS1) interfaces into packet resource partitions (PVCs) in the media gateway. LIF is used for: AAL5 (VoIP) switching AAL2 (VoATM) switching, only if support virtual gateway "


class CVoiceTonePlanIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the type of index for identifying a voice tone plane in a Media gateway."


class CVoiceTonePlanIndexOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention uniquely identifies the voice tone plan to be used in a voice DS0 group. The value of 0 means the default tone plan specified in the media gateway (the value of cMediaGwCcCfgDefaultTonePlanId) to be used. A value greater than 0 means the tone plan specified by the index of the cvtcTonePlanTable to be used (same as cvtcTonePlanId)."


class CCallControlProfileIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the type of index that is used for identifying a call control profile of XGCP and H.248 protocol."


class CCallControlProfileIndexOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the CCallControlProfileIndex convention. The latter defines a greater than zero value used to identify a call control profile in a media gateway. This extension permits the additional value of zero. The value of '0' means the default call control profile of the media gateway."


class CCallControlJitterDelayMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("adaptive", 1),
          ("fixed", 2))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the jitter buffer mode in a call connection. adaptive(1) - means to use jitter nominal delay as the initial jitter buffers size and let the DSP pick the optimal value of the jitter buffer size between the range of jitter maximum delay and jitter minimum delay. fixed(2) - means to use a constant jitter buffer size which is specified by jitter nominal delay. "


# MIB Managed Objects in the order of their OIDs

_CiscoMediaGatewayMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoMediaGatewayMIBNotifs = _CiscoMediaGatewayMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 0)
)
_CiscoMediaGatewayMIBObjects_ObjectIdentity = ObjectIdentity
ciscoMediaGatewayMIBObjects = _CiscoMediaGatewayMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1)
)
_CMediaGwConfig_ObjectIdentity = ObjectIdentity
cMediaGwConfig = _CMediaGwConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1)
)
_CMediaGwTable_Object = MibTable
cMediaGwTable = _CMediaGwTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cMediaGwTable.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwTable.setDescription("This table contains the global media gateway parameters information. It supports the modification of the global media gateway parameters.")
_CMediaGwEntry_Object = MibTableRow
cMediaGwEntry = _CMediaGwEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1)
)
cMediaGwEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
)
if mibBuilder.loadTexts:
    cMediaGwEntry.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwEntry.setDescription("A Media Gateway Entry. At system power-up, an entry is created by the agent if the system detects a media gateway module has been added to the system, and an entry is deleted if the entry associated media gateway module has been removed from the system.")


class _CmgwIndex_Type(Integer32):
    """Custom type cmgwIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CmgwIndex_Type.__name__ = "Integer32"
_CmgwIndex_Object = MibTableColumn
cmgwIndex = _CmgwIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1, 1),
    _CmgwIndex_Type()
)
cmgwIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmgwIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIndex.setDescription("An index that uniquely identifies an entry in the cMediaGwTable.")


class _CmgwDomainName_Type(SnmpAdminString):
    """Custom type cmgwDomainName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CmgwDomainName_Type.__name__ = "SnmpAdminString"
_CmgwDomainName_Object = MibTableColumn
cmgwDomainName = _CmgwDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1, 2),
    _CmgwDomainName_Type()
)
cmgwDomainName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cmgwDomainName.setDescription("This object is used to represent a domain name under which the Media Gateway could also be registered in a DNS name server. The value of this object reflects the value of cmgwConfigDomainName from the entry with a value of 'gateway(1)' for object cmgwConfigDomainNameEntity of cMediaGwDomainNameConfigTable. If there is no entry in cMediaGwDomainNameConfigTable with 'gateway(1)' of cmgwConfigDomainNameEntity, then the value of this object will be empty string.")
_CmgwPhysicalIndex_Type = EntPhysicalIndexOrZero
_CmgwPhysicalIndex_Object = MibTableColumn
cmgwPhysicalIndex = _CmgwPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1, 3),
    _CmgwPhysicalIndex_Type()
)
cmgwPhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmgwPhysicalIndex.setDescription("This object represents the entPhysicalIndex of the card in which media gateway is running. It will contain value 0 if the entPhysicalIndex value is not available or not applicable")
_CmgwServiceState_Type = CGwServiceState
_CmgwServiceState_Object = MibTableColumn
cmgwServiceState = _CmgwServiceState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1, 4),
    _CmgwServiceState_Type()
)
cmgwServiceState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwServiceState.setStatus("current")
if mibBuilder.loadTexts:
    cmgwServiceState.setDescription("This object indicates the current service state of the Media Gateway. This object is controlled by 'cmgwAdminState' object.")
_CmgwAdminState_Type = CGwAdminState
_CmgwAdminState_Object = MibTableColumn
cmgwAdminState = _CmgwAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1, 5),
    _CmgwAdminState_Type()
)
cmgwAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmgwAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cmgwAdminState.setDescription("This object is used to change the service state of the Media Gateway from inService to outOfService or from outOfService to inService. The resulting service state of the gateway is represented by 'cmgwServiceState'.")


class _CmgwGraceTime_Type(Integer32):
    """Custom type cmgwGraceTime based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_CmgwGraceTime_Type.__name__ = "Integer32"
_CmgwGraceTime_Object = MibTableColumn
cmgwGraceTime = _CmgwGraceTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1, 6),
    _CmgwGraceTime_Type()
)
cmgwGraceTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmgwGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    cmgwGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmgwGraceTime.setDescription("This object is used to represent grace period. The grace period (restart delay in RSIP message) is expressed in a number of seconds. It means how soon the gateway will be taken out of service. The value -1 indicates that the grace period time is disabled.")


class _CmgwVtMappingMode_Type(Integer32):
    """Custom type cmgwVtMappingMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("standard", 1),
          ("titan", 2))
    )


_CmgwVtMappingMode_Type.__name__ = "Integer32"
_CmgwVtMappingMode_Object = MibTableColumn
cmgwVtMappingMode = _CmgwVtMappingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1, 7),
    _CmgwVtMappingMode_Type()
)
cmgwVtMappingMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmgwVtMappingMode.setStatus("current")
if mibBuilder.loadTexts:
    cmgwVtMappingMode.setDescription("This object is used to represent the VT (sonet Virtual Tributary) counting. standard - standard counting (based on Bellcore TR253) titan - TITAN5500 counting (based on Tellabs TITAN 5500) Note: 'titan' is valid only if sonet line medium type (sonetMediumType of SONET-MIB) is 'sonet' and sonet path payload type (cspSonetPathPayload of CISCO-SONET-MIB) is 'vt15vc11'. ")


class _CmgwSrcFilterEnabled_Type(TruthValue):
    """Custom type cmgwSrcFilterEnabled based on TruthValue"""
    defaultValue = 2


_CmgwSrcFilterEnabled_Type.__name__ = "TruthValue"
_CmgwSrcFilterEnabled_Object = MibTableColumn
cmgwSrcFilterEnabled = _CmgwSrcFilterEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1, 8),
    _CmgwSrcFilterEnabled_Type()
)
cmgwSrcFilterEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmgwSrcFilterEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSrcFilterEnabled.setDescription("This object is used to enable or disable the source IP and port filtering with MGC for security consideration as follows: 'true' - source IP and port filter is enabled 'false' - source IP and port filter is disable ")


class _CmgwLawInterceptEnabled_Type(TruthValue):
    """Custom type cmgwLawInterceptEnabled based on TruthValue"""
    defaultValue = 2


_CmgwLawInterceptEnabled_Type.__name__ = "TruthValue"
_CmgwLawInterceptEnabled_Object = MibTableColumn
cmgwLawInterceptEnabled = _CmgwLawInterceptEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1, 9),
    _CmgwLawInterceptEnabled_Type()
)
cmgwLawInterceptEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmgwLawInterceptEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmgwLawInterceptEnabled.setDescription("This object is used to enable or disable the lawful intercept for government. as follows: 'true' - enable lawful intercept 'false' - disable lawful intercept ")


class _CmgwV23Enabled_Type(TruthValue):
    """Custom type cmgwV23Enabled based on TruthValue"""
    defaultValue = 2


_CmgwV23Enabled_Type.__name__ = "TruthValue"
_CmgwV23Enabled_Object = MibTableColumn
cmgwV23Enabled = _CmgwV23Enabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 1, 1, 10),
    _CmgwV23Enabled_Type()
)
cmgwV23Enabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmgwV23Enabled.setStatus("current")
if mibBuilder.loadTexts:
    cmgwV23Enabled.setDescription("This object is to enable or disable V23 tone. Setting the object value to 'true', will cause VXSM (Voice Switching Service Module) to detect V23 tone. ")
_CmgwSignalProtocolTable_Object = MibTable
cmgwSignalProtocolTable = _CmgwSignalProtocolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cmgwSignalProtocolTable.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalProtocolTable.setDescription("This table contains the available signaling protocols that are supported by the media gateway for communication with MGCs.")
_CmgwSignalProtocolEntry_Object = MibTableRow
cmgwSignalProtocolEntry = _CmgwSignalProtocolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 2, 1)
)
cmgwSignalProtocolEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolIndex"),
)
if mibBuilder.loadTexts:
    cmgwSignalProtocolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalProtocolEntry.setDescription("Each entry represents an signaling protocol supported by the media gateway.")


class _CmgwSignalProtocolIndex_Type(Integer32):
    """Custom type cmgwSignalProtocolIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CmgwSignalProtocolIndex_Type.__name__ = "Integer32"
_CmgwSignalProtocolIndex_Object = MibTableColumn
cmgwSignalProtocolIndex = _CmgwSignalProtocolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 2, 1, 1),
    _CmgwSignalProtocolIndex_Type()
)
cmgwSignalProtocolIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmgwSignalProtocolIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalProtocolIndex.setDescription("An index that uniquely identifies an entry in cmgwSignalProtocolTable.")


class _CmgwSignalProtocol_Type(Integer32):
    """Custom type cmgwSignalProtocol based on Integer32"""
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
        *(("other", 1),
          ("mgcp", 2),
          ("h248", 3),
          ("tgcp", 4))
    )


_CmgwSignalProtocol_Type.__name__ = "Integer32"
_CmgwSignalProtocol_Object = MibTableColumn
cmgwSignalProtocol = _CmgwSignalProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 2, 1, 2),
    _CmgwSignalProtocol_Type()
)
cmgwSignalProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwSignalProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalProtocol.setDescription("This object is used to represent the protocol type. other - None of the following types. mgcp - Media Gateway Control Protocol h248 - Media Gateway Control (ITU H.248) tgcp - Trunking Gateway Control Protocol")


class _CmgwSignalProtocolVersion_Type(SnmpAdminString):
    """Custom type cmgwSignalProtocolVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_CmgwSignalProtocolVersion_Type.__name__ = "SnmpAdminString"
_CmgwSignalProtocolVersion_Object = MibTableColumn
cmgwSignalProtocolVersion = _CmgwSignalProtocolVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 2, 1, 3),
    _CmgwSignalProtocolVersion_Type()
)
cmgwSignalProtocolVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwSignalProtocolVersion.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalProtocolVersion.setReference("MCGP 1.0 is documented in RFC2705.")
if mibBuilder.loadTexts:
    cmgwSignalProtocolVersion.setDescription("This object is used to represent the protocol version. For example cmgwSignalProtocol is 'mgcp(2)' and this object is string '1.0'. cmgwSignalProtocol is 'h248(3)' and this object is set to '2.0'.")
_CmgwSignalProtocolPort_Type = CiscoPort
_CmgwSignalProtocolPort_Object = MibTableColumn
cmgwSignalProtocolPort = _CmgwSignalProtocolPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 2, 1, 4),
    _CmgwSignalProtocolPort_Type()
)
cmgwSignalProtocolPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmgwSignalProtocolPort.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalProtocolPort.setDescription("This object is used to represent the UDP port associated with the protocol. If the value of cmgwSignalProtocol is 'mgcp(2)' and the value of cmgwSignalProtcolVersion is '1.0', the default value of this object is '2727'. If the value of cmgwSignalProtocol is 'h248(3)' and the value of cmgwSignalProtcolVersion is '1.0', the default value of this object is '2944'.")
_CmgwSignalMgcProtocolPort_Type = InetPortNumber
_CmgwSignalMgcProtocolPort_Object = MibTableColumn
cmgwSignalMgcProtocolPort = _CmgwSignalMgcProtocolPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 2, 1, 5),
    _CmgwSignalMgcProtocolPort_Type()
)
cmgwSignalMgcProtocolPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmgwSignalMgcProtocolPort.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalMgcProtocolPort.setDescription("This object specifies the protocol port of the Media Gateway Controller (MGC). If the value of cmgwSignalProtocol is 'mgcp(2)' or 'tgcp(4)' and the value of cmgwSignalProtcolVersion is '1.0', the default value of this object is '2427'. If the value of cmgwSignalProtocol is 'h248(3)' and the value of cmgwSignalProtcolVersion is '1.0', the default value of this object is '2944'.")


class _CmgwSignalProtocolPreference_Type(Integer32):
    """Custom type cmgwSignalProtocolPreference based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CmgwSignalProtocolPreference_Type.__name__ = "Integer32"
_CmgwSignalProtocolPreference_Object = MibTableColumn
cmgwSignalProtocolPreference = _CmgwSignalProtocolPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 2, 1, 6),
    _CmgwSignalProtocolPreference_Type()
)
cmgwSignalProtocolPreference.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmgwSignalProtocolPreference.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalProtocolPreference.setDescription("This object specifies the preference of the signal protocol supported in the media gateway. If this object is set to 0, the corresponding signal protocol will not be used by the gateway. The value of this object is unique within the corresponding gateway. The entry with lower value has higher preference.")


class _CmgwSignalProtocolConfigVer_Type(SnmpAdminString):
    """Custom type cmgwSignalProtocolConfigVer based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_CmgwSignalProtocolConfigVer_Type.__name__ = "SnmpAdminString"
_CmgwSignalProtocolConfigVer_Object = MibTableColumn
cmgwSignalProtocolConfigVer = _CmgwSignalProtocolConfigVer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 2, 1, 7),
    _CmgwSignalProtocolConfigVer_Type()
)
cmgwSignalProtocolConfigVer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmgwSignalProtocolConfigVer.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalProtocolConfigVer.setDescription("This object specifies the protocol version used by the gateway in the messages to MGC in order to exchange the service capabilities. For example cmgwSignalProtocol is 'h248(3)' and this object can be string '1' or '1.0', '2' or '2.0'. 'MAX' is a special string indicating the gateway will use the highest protocol version supported in the gateway, but it can be changed to lower version after it negotiates with MGC. The final negotiated protocol version will be indicated in cmgwSignalProtocolVersion. The version strings other than 'MAX' can be specified for the gateway to communicate with the MGC which doesn't support service capabilities negotiation. For example if a MGC supports only version 1.0 MGCP, this object should be set to '1' to instruct the gateway using MGCP version 1.0 format messages to communicate with MGC. ")
_CMediaGwIpConfigTable_Object = MibTable
cMediaGwIpConfigTable = _CMediaGwIpConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cMediaGwIpConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwIpConfigTable.setDescription("This table contains a list of media gateway IP address and the IP address associated interface information. If IP address associated interface is PVC, only aal5 control PVC or aal5 bearer PVC are valid. When the PVC is aal5 control, the IP address is used to communicate to MGC; when the PVC is aal5 bearer, the IP address is used to communicate to other gateway. The PVC information is kept in cwAtmChanExtConfigTable: cwacChanPvcType: aal5/aal2/aal1 cwacChanApplication: control/bearer/signaling If IP address associated interface is not PVC, refer to the IP addresses associated interface table for the usage of IP address.")
_CMediaGwIpConfigEntry_Object = MibTableRow
cMediaGwIpConfigEntry = _CMediaGwIpConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1)
)
cMediaGwIpConfigEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIpConfigIndex"),
)
if mibBuilder.loadTexts:
    cMediaGwIpConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwIpConfigEntry.setDescription("A Media Gateway IP configuration entry. Each entry represents a media gateway IP address for MGCs to communicate with the media gateway.")


class _CmgwIpConfigIndex_Type(Integer32):
    """Custom type cmgwIpConfigIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CmgwIpConfigIndex_Type.__name__ = "Integer32"
_CmgwIpConfigIndex_Object = MibTableColumn
cmgwIpConfigIndex = _CmgwIpConfigIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1, 1),
    _CmgwIpConfigIndex_Type()
)
cmgwIpConfigIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmgwIpConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIpConfigIndex.setDescription("A unique index to identify each media gateway IP address.")
_CmgwIpConfigIfIndex_Type = InterfaceIndexOrZero
_CmgwIpConfigIfIndex_Object = MibTableColumn
cmgwIpConfigIfIndex = _CmgwIpConfigIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1, 2),
    _CmgwIpConfigIfIndex_Type()
)
cmgwIpConfigIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwIpConfigIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIpConfigIfIndex.setDescription("This object is ifIndex of the interface which is associated to the media gateway IP address. For ATM interface, the IP address should be associated to an existing PVC: cmgwIpConfigIfIndex represents port of the PVC cmgwIpConfigVpi represents VPI of the PVC cmgwIpConfigVci represents VCI of the PVC And one PVC only can be associated with one IP address. If this object is set to zero which means the IP address is not associated to any interface.")


class _CmgwIpConfigVpi_Type(Integer32):
    """Custom type cmgwIpConfigVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 4095),
    )


_CmgwIpConfigVpi_Type.__name__ = "Integer32"
_CmgwIpConfigVpi_Object = MibTableColumn
cmgwIpConfigVpi = _CmgwIpConfigVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1, 3),
    _CmgwIpConfigVpi_Type()
)
cmgwIpConfigVpi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwIpConfigVpi.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIpConfigVpi.setDescription("This object represents VPI of the PVC which is associated to the IP address. If the IP address is not associated to PVC, the value of this object is set to -1.")


class _CmgwIpConfigVci_Type(Integer32):
    """Custom type cmgwIpConfigVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_CmgwIpConfigVci_Type.__name__ = "Integer32"
_CmgwIpConfigVci_Object = MibTableColumn
cmgwIpConfigVci = _CmgwIpConfigVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1, 4),
    _CmgwIpConfigVci_Type()
)
cmgwIpConfigVci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwIpConfigVci.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIpConfigVci.setDescription("This object represents VCI of the PVC which is associated to the IP address. If the IP address is not associated to PVC, the value of this object is set to -1.")


class _CmgwIpConfigAddrType_Type(InetAddressType):
    """Custom type cmgwIpConfigAddrType based on InetAddressType"""
    defaultValue = 1


_CmgwIpConfigAddrType_Type.__name__ = "InetAddressType"
_CmgwIpConfigAddrType_Object = MibTableColumn
cmgwIpConfigAddrType = _CmgwIpConfigAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1, 5),
    _CmgwIpConfigAddrType_Type()
)
cmgwIpConfigAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwIpConfigAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIpConfigAddrType.setDescription("This object is the IP address type. ")
_CmgwIpConfigAddress_Type = InetAddress
_CmgwIpConfigAddress_Object = MibTableColumn
cmgwIpConfigAddress = _CmgwIpConfigAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1, 6),
    _CmgwIpConfigAddress_Type()
)
cmgwIpConfigAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwIpConfigAddress.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIpConfigAddress.setDescription("The configured IP address of media gateway. This object can not be modified. ")
_CmgwIpConfigSubnetMask_Type = InetAddressPrefixLength
_CmgwIpConfigSubnetMask_Object = MibTableColumn
cmgwIpConfigSubnetMask = _CmgwIpConfigSubnetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1, 7),
    _CmgwIpConfigSubnetMask_Type()
)
cmgwIpConfigSubnetMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwIpConfigSubnetMask.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIpConfigSubnetMask.setDescription("This object is used to specify the number of leading one bits which from the mask to be logical-ANDed with the media gateway address before being compared to the value in the cmgwIpCofigAddress. Any assignment (implicit or otherwise) of an instance of this object to a value x must be rejected if the bitwise logical-AND of the mask formed from x with the value of the corresponding instance of the cmgwIpCofigAddress object is not equal to cmgwIpCofigAddress.")


class _CmgwIpConfigDefaultGwIp_Type(TruthValue):
    """Custom type cmgwIpConfigDefaultGwIp based on TruthValue"""
    defaultValue = 2


_CmgwIpConfigDefaultGwIp_Type.__name__ = "TruthValue"
_CmgwIpConfigDefaultGwIp_Object = MibTableColumn
cmgwIpConfigDefaultGwIp = _CmgwIpConfigDefaultGwIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1, 8),
    _CmgwIpConfigDefaultGwIp_Type()
)
cmgwIpConfigDefaultGwIp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwIpConfigDefaultGwIp.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIpConfigDefaultGwIp.setDescription("This object specifies cmgwIpConfigAddress of the entry will become the default gateway address. This object can be set to 'true' for only one entry in the table.")


class _CmgwIpConfigForRemoteMapping_Type(TruthValue):
    """Custom type cmgwIpConfigForRemoteMapping based on TruthValue"""
    defaultValue = 2


_CmgwIpConfigForRemoteMapping_Type.__name__ = "TruthValue"
_CmgwIpConfigForRemoteMapping_Object = MibTableColumn
cmgwIpConfigForRemoteMapping = _CmgwIpConfigForRemoteMapping_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1, 9),
    _CmgwIpConfigForRemoteMapping_Type()
)
cmgwIpConfigForRemoteMapping.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwIpConfigForRemoteMapping.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIpConfigForRemoteMapping.setDescription("This object specifies whether the address defined in cmgwIpConfigAddress is the address mapping at the remote end of this PVC. If this object is set to 'true', the address defined in cmgwIpConfigAddress is for the remote end of the PVC. If this object is set to 'false', the address defined in cmgwIpConfigAddress is for the local end of the PVC.")
_CmgwIpConfigRowStatus_Type = RowStatus
_CmgwIpConfigRowStatus_Object = MibTableColumn
cmgwIpConfigRowStatus = _CmgwIpConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 3, 1, 10),
    _CmgwIpConfigRowStatus_Type()
)
cmgwIpConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwIpConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmgwIpConfigRowStatus.setDescription("This object is used to add and delete an entry. When an entry of the table is created, the following objects are mandatory: cmgwIpConfigIfIndex cmgwIpConfigVpi cmgwIpConfigVci cmgwIpConfigAddress cmgwIpConfigSubnetMask These objects can not be modified after the value of this object is set to 'active'. Modification can only be done by deleting and re-adding the entry again. After the system verify the validity of the data, it will set the cmgwIpConfigRowStatus to 'active'.")
_CMediaGwDomainNameConfigTable_Object = MibTable
cMediaGwDomainNameConfigTable = _CMediaGwDomainNameConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cMediaGwDomainNameConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwDomainNameConfigTable.setDescription("This table provides the domain names which are configured by users. The domain names can be used to represent IP addresses for: gateway External DNS name server MGC (call agent) ")
_CMediaGwDomainNameConfigEntry_Object = MibTableRow
cMediaGwDomainNameConfigEntry = _CMediaGwDomainNameConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 4, 1)
)
cMediaGwDomainNameConfigEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwConfigDomainNameIndex"),
)
if mibBuilder.loadTexts:
    cMediaGwDomainNameConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwDomainNameConfigEntry.setDescription("Each entry represents a domain name used in the system. Creation and deletion are supported. Modification is prohibited.")


class _CmgwConfigDomainNameIndex_Type(Integer32):
    """Custom type cmgwConfigDomainNameIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 128),
    )


_CmgwConfigDomainNameIndex_Type.__name__ = "Integer32"
_CmgwConfigDomainNameIndex_Object = MibTableColumn
cmgwConfigDomainNameIndex = _CmgwConfigDomainNameIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 4, 1, 1),
    _CmgwConfigDomainNameIndex_Type()
)
cmgwConfigDomainNameIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmgwConfigDomainNameIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmgwConfigDomainNameIndex.setDescription("An index that is uniquely identifies a domain name configured in the system.")


class _CmgwConfigDomainNameEntity_Type(Integer32):
    """Custom type cmgwConfigDomainNameEntity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("gateway", 1),
          ("dnsServer", 2),
          ("mgc", 3))
    )


_CmgwConfigDomainNameEntity_Type.__name__ = "Integer32"
_CmgwConfigDomainNameEntity_Object = MibTableColumn
cmgwConfigDomainNameEntity = _CmgwConfigDomainNameEntity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 4, 1, 2),
    _CmgwConfigDomainNameEntity_Type()
)
cmgwConfigDomainNameEntity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwConfigDomainNameEntity.setStatus("current")
if mibBuilder.loadTexts:
    cmgwConfigDomainNameEntity.setDescription("This object indicates which entity to use this domain name. gateway(1) - The domain name of media gateway. With the same cmgwIndex, there is one and only one entry allowed with the value 'gateway(1)' of this object. dnsServer(2) - The domain name of DNS name server that is used by Media gateway to find Internet Network Address from a DNS name. mgc(3) - The domain name of a MGC (Media Gateway Controller) associated with the media gateway. ")


class _CmgwConfigDomainName_Type(SnmpAdminString):
    """Custom type cmgwConfigDomainName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CmgwConfigDomainName_Type.__name__ = "SnmpAdminString"
_CmgwConfigDomainName_Object = MibTableColumn
cmgwConfigDomainName = _CmgwConfigDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 4, 1, 3),
    _CmgwConfigDomainName_Type()
)
cmgwConfigDomainName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwConfigDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cmgwConfigDomainName.setDescription("This object specifies the domain name. The domain name should be unique if there are more than one entries having the same value in the object cmgwConfigDomainNameEntity. For example, the gateway domain name should be unique if the cmgwConfigDomainNameEntity has the value of 'gateway(1)'.")
_CmgwConfigDomainNameRowStatus_Type = RowStatus
_CmgwConfigDomainNameRowStatus_Object = MibTableColumn
cmgwConfigDomainNameRowStatus = _CmgwConfigDomainNameRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 4, 1, 4),
    _CmgwConfigDomainNameRowStatus_Type()
)
cmgwConfigDomainNameRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwConfigDomainNameRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmgwConfigDomainNameRowStatus.setDescription("This object is used to add and delete an entry. When an entry is created, the following objects are mandatory: cmgwConfigDomainName cmgwConfigDomainNameEntity When deleting domain name of DNS name server (cmgwConfigDomainNameEntity is dnsServer (2)), the cMediaGwDnsIpConfigTable should be empty. Adding/deleting entry with cmgwConfigDomainNameEntity of 'mgc' will cause adding/deleting entry in cMgcConfigTable (CISCO-MGC-MIB) automatically. The cmgwConfigDomainName and cmgwConfigDomainNameEntity can not be modified if the value of this object is 'active'. ")
_CMediaGwDnsIpConfigTable_Object = MibTable
cMediaGwDnsIpConfigTable = _CMediaGwDnsIpConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cMediaGwDnsIpConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwDnsIpConfigTable.setDescription("There is only one DNS name server on a gateway and the domain name of the DNS name server is put on cMediaGwDomainNameConfigTable with 'dnsServer (2)'. There could be multi IP addresses are associated with the DNS name server, this table is used to store these IP addresses. If any domain name using external resolution, the last entry of this table is not allowed to be deleted.")
_CMediaGwDnsIpConfigEntry_Object = MibTableRow
cMediaGwDnsIpConfigEntry = _CMediaGwDnsIpConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 5, 1)
)
cMediaGwDnsIpConfigEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsIpIndex"),
)
if mibBuilder.loadTexts:
    cMediaGwDnsIpConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwDnsIpConfigEntry.setDescription("Each entry represents an IP address of the DNS name server.")


class _CmgwDnsIpIndex_Type(Integer32):
    """Custom type cmgwDnsIpIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6),
    )


_CmgwDnsIpIndex_Type.__name__ = "Integer32"
_CmgwDnsIpIndex_Object = MibTableColumn
cmgwDnsIpIndex = _CmgwDnsIpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 5, 1, 1),
    _CmgwDnsIpIndex_Type()
)
cmgwDnsIpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmgwDnsIpIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmgwDnsIpIndex.setDescription("An index that uniquely identifies an IP address of DNS name server.")


class _CmgwDnsDomainName_Type(SnmpAdminString):
    """Custom type cmgwDnsDomainName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CmgwDnsDomainName_Type.__name__ = "SnmpAdminString"
_CmgwDnsDomainName_Object = MibTableColumn
cmgwDnsDomainName = _CmgwDnsDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 5, 1, 2),
    _CmgwDnsDomainName_Type()
)
cmgwDnsDomainName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwDnsDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cmgwDnsDomainName.setDescription("The domain name of DNS name server. The value of this object reflects the value of cmgwConfigDomainName from the entry with a value of 'dnsServer(2)' for object cmgwConfigDomainNameEntity of cMediaGwDomainNameConfigTable. If there is no entry in cMediaGwDomainNameConfigTable with 'dnsServer(2)' of cmgwConfigDomainNameEntity, then the value of this object will be empty string.")


class _CmgwDnsIpType_Type(InetAddressType):
    """Custom type cmgwDnsIpType based on InetAddressType"""
    defaultValue = 1


_CmgwDnsIpType_Type.__name__ = "InetAddressType"
_CmgwDnsIpType_Object = MibTableColumn
cmgwDnsIpType = _CmgwDnsIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 5, 1, 3),
    _CmgwDnsIpType_Type()
)
cmgwDnsIpType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwDnsIpType.setStatus("current")
if mibBuilder.loadTexts:
    cmgwDnsIpType.setDescription("DNS name server IP address type.")
_CmgwDnsIp_Type = InetAddress
_CmgwDnsIp_Object = MibTableColumn
cmgwDnsIp = _CmgwDnsIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 5, 1, 4),
    _CmgwDnsIp_Type()
)
cmgwDnsIp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwDnsIp.setStatus("current")
if mibBuilder.loadTexts:
    cmgwDnsIp.setDescription("The IP address of DNS name server. The IP address of DNS name server must be unique in this table.")
_CmgwDnsIpRowStatus_Type = RowStatus
_CmgwDnsIpRowStatus_Object = MibTableColumn
cmgwDnsIpRowStatus = _CmgwDnsIpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 5, 1, 5),
    _CmgwDnsIpRowStatus_Type()
)
cmgwDnsIpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmgwDnsIpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmgwDnsIpRowStatus.setDescription("This object is used to add and delete an entry. When an entry of the table is created, the value of this object should be set to 'createAndGo' and the following objects are mandatory: cmgwDnsIp When the user wants to delete the entry, the value of this object should be set to 'destroy'. The entry can not be modified if the value of this object is 'active'.")
_CmgwLifTable_Object = MibTable
cmgwLifTable = _CmgwLifTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cmgwLifTable.setStatus("current")
if mibBuilder.loadTexts:
    cmgwLifTable.setDescription("This table is for managing LIF (Logical Interface) in a media gateway. LIF is a logical interface which groups the TDM DSx1s associated with a set of packet resource partitions (PVCs) in a media gateway. LIF is used for: 1. VoIP switching 2. VoATM switching ")
_CmgwLifEntry_Object = MibTableRow
cmgwLifEntry = _CmgwLifEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 6, 1)
)
cmgwLifEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwLifNumber"),
)
if mibBuilder.loadTexts:
    cmgwLifEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmgwLifEntry.setDescription("An entry of this table is created by the media gateway when it supports the VoIP/VoATM application.")
_CmgwLifNumber_Type = GatewayLifNumber
_CmgwLifNumber_Object = MibTableColumn
cmgwLifNumber = _CmgwLifNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 6, 1, 1),
    _CmgwLifNumber_Type()
)
cmgwLifNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmgwLifNumber.setStatus("current")
if mibBuilder.loadTexts:
    cmgwLifNumber.setDescription("An index that uniquely identifies a LIF in the media gateway.")


class _CmgwLifPvcCount_Type(Gauge32):
    """Custom type cmgwLifPvcCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_CmgwLifPvcCount_Type.__name__ = "Gauge32"
_CmgwLifPvcCount_Object = MibTableColumn
cmgwLifPvcCount = _CmgwLifPvcCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 6, 1, 2),
    _CmgwLifPvcCount_Type()
)
cmgwLifPvcCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwLifPvcCount.setStatus("current")
if mibBuilder.loadTexts:
    cmgwLifPvcCount.setDescription("This object represents the total number of PVC within this LIF. When users associate/disassociate a PVC with a LIF by giving a non-zero/zero value of cwacChanLifNum in cwAtmChanExtConfigTable, the value of this object will be incremented/decremented accordingly. The value zero means there is no PVC associated with the LIF.")


class _CmgwLifVoiceIfCount_Type(Gauge32):
    """Custom type cmgwLifVoiceIfCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_CmgwLifVoiceIfCount_Type.__name__ = "Gauge32"
_CmgwLifVoiceIfCount_Object = MibTableColumn
cmgwLifVoiceIfCount = _CmgwLifVoiceIfCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 6, 1, 3),
    _CmgwLifVoiceIfCount_Type()
)
cmgwLifVoiceIfCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwLifVoiceIfCount.setStatus("current")
if mibBuilder.loadTexts:
    cmgwLifVoiceIfCount.setDescription("This object represents the total number of Voice Interfaces within this LIF. When users associate/disassociate a Voice Interface with a LIF by giving a non-zero/zero value of ccasVoiceCfgLifNumber for the DS0 group in ccasVoiceExtCfgTable, the value of this object will be incremented/decremented accordingly. The value zero means there is no Voice Interface associated with the LIF.")
_CMediaGwCallControlConfigTable_Object = MibTable
cMediaGwCallControlConfigTable = _CMediaGwCallControlConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7)
)
if mibBuilder.loadTexts:
    cMediaGwCallControlConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCallControlConfigTable.setDescription("This table defines general call control attributes for the media gateway.")
_CMediaGwCallControlConfigEntry_Object = MibTableRow
cMediaGwCallControlConfigEntry = _CMediaGwCallControlConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1)
)
cMediaGwCallControlConfigEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
)
if mibBuilder.loadTexts:
    cMediaGwCallControlConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCallControlConfigEntry.setDescription("One entry for each media gateway which supports call control protocol.")


class _CMediaGwCcCfgControlTos_Type(Unsigned32):
    """Custom type cMediaGwCcCfgControlTos based on Unsigned32"""
    defaultValue = 96

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CMediaGwCcCfgControlTos_Type.__name__ = "Unsigned32"
_CMediaGwCcCfgControlTos_Object = MibTableColumn
cMediaGwCcCfgControlTos = _CMediaGwCcCfgControlTos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 1),
    _CMediaGwCcCfgControlTos_Type()
)
cMediaGwCcCfgControlTos.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgControlTos.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgControlTos.setDescription("This object specifies Type Of Service (TOS) field of IP header for the signaling control packet in VoIP application.")


class _CMediaGwCcCfgBearerTos_Type(Unsigned32):
    """Custom type cMediaGwCcCfgBearerTos based on Unsigned32"""
    defaultValue = 160

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CMediaGwCcCfgBearerTos_Type.__name__ = "Unsigned32"
_CMediaGwCcCfgBearerTos_Object = MibTableColumn
cMediaGwCcCfgBearerTos = _CMediaGwCcCfgBearerTos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 2),
    _CMediaGwCcCfgBearerTos_Type()
)
cMediaGwCcCfgBearerTos.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgBearerTos.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgBearerTos.setDescription("This object specifies Type Of Service (TOS) field of IP header for the voice payload packet in VoIP application.")


class _CMediaGwCcCfgNtePayload_Type(Unsigned32):
    """Custom type cMediaGwCcCfgNtePayload based on Unsigned32"""
    defaultValue = 101

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(96, 127),
    )


_CMediaGwCcCfgNtePayload_Type.__name__ = "Unsigned32"
_CMediaGwCcCfgNtePayload_Object = MibTableColumn
cMediaGwCcCfgNtePayload = _CMediaGwCcCfgNtePayload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 3),
    _CMediaGwCcCfgNtePayload_Type()
)
cMediaGwCcCfgNtePayload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgNtePayload.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgNtePayload.setReference("RFC2833, 3. RTP Payload Format for Named Telephone Events")
if mibBuilder.loadTexts:
    cMediaGwCcCfgNtePayload.setDescription("This object specifies NTE (Named Telephony Events) payload type.")


class _CMediaGwCcCfgNsePayload_Type(Unsigned32):
    """Custom type cMediaGwCcCfgNsePayload based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(98, 117),
    )


_CMediaGwCcCfgNsePayload_Type.__name__ = "Unsigned32"
_CMediaGwCcCfgNsePayload_Object = MibTableColumn
cMediaGwCcCfgNsePayload = _CMediaGwCcCfgNsePayload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 4),
    _CMediaGwCcCfgNsePayload_Type()
)
cMediaGwCcCfgNsePayload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgNsePayload.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgNsePayload.setDescription("This object specifies NSE (Network Signaling Events) payload type.")


class _CMediaGwCcCfgNseRespTimer_Type(Unsigned32):
    """Custom type cMediaGwCcCfgNseRespTimer based on Unsigned32"""
    defaultValue = 1000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(250, 10000),
    )


_CMediaGwCcCfgNseRespTimer_Type.__name__ = "Unsigned32"
_CMediaGwCcCfgNseRespTimer_Object = MibTableColumn
cMediaGwCcCfgNseRespTimer = _CMediaGwCcCfgNseRespTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 5),
    _CMediaGwCcCfgNseRespTimer_Type()
)
cMediaGwCcCfgNseRespTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgNseRespTimer.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgNseRespTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cMediaGwCcCfgNseRespTimer.setDescription("This object specifies Network Signaling Event (NSE) timeout value.")


class _CMediaGwCcCfgVbdJitterDelayMode_Type(CCallControlJitterDelayMode):
    """Custom type cMediaGwCcCfgVbdJitterDelayMode based on CCallControlJitterDelayMode"""
    defaultValue = 2


_CMediaGwCcCfgVbdJitterDelayMode_Type.__name__ = "CCallControlJitterDelayMode"
_CMediaGwCcCfgVbdJitterDelayMode_Object = MibTableColumn
cMediaGwCcCfgVbdJitterDelayMode = _CMediaGwCcCfgVbdJitterDelayMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 6),
    _CMediaGwCcCfgVbdJitterDelayMode_Type()
)
cMediaGwCcCfgVbdJitterDelayMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterDelayMode.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterDelayMode.setDescription("The object specifies the jitter buffer mode applied to a VBD (Voice Band Data) call connection. adaptive - means to use cMediaGwCcCfgVbdJitterNomDelay as the initial jitter buffers size and let the DSP pick the optimal value of the jitter buffer size between the range of cMediaGwCcCfgVbcJitterMaxDelay and cMediaGwCcCfgVbcJitterMinDelay. fixed - means to use a constant jitter buffer size which is specified by cMediaGwCcCfgVbdJitterNomDelay. ")


class _CMediaGwCcCfgVbdJitterMaxDelay_Type(Unsigned32):
    """Custom type cMediaGwCcCfgVbdJitterMaxDelay based on Unsigned32"""
    defaultValue = 135

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(20, 135),
    )


_CMediaGwCcCfgVbdJitterMaxDelay_Type.__name__ = "Unsigned32"
_CMediaGwCcCfgVbdJitterMaxDelay_Object = MibTableColumn
cMediaGwCcCfgVbdJitterMaxDelay = _CMediaGwCcCfgVbdJitterMaxDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 7),
    _CMediaGwCcCfgVbdJitterMaxDelay_Type()
)
cMediaGwCcCfgVbdJitterMaxDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterMaxDelay.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterMaxDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterMaxDelay.setDescription("This object specifies the maximum jitter buffer size in VBD (Voice Band Data)")


class _CMediaGwCcCfgVbdJitterNomDelay_Type(Unsigned32):
    """Custom type cMediaGwCcCfgVbdJitterNomDelay based on Unsigned32"""
    defaultValue = 70

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 135),
    )


_CMediaGwCcCfgVbdJitterNomDelay_Type.__name__ = "Unsigned32"
_CMediaGwCcCfgVbdJitterNomDelay_Object = MibTableColumn
cMediaGwCcCfgVbdJitterNomDelay = _CMediaGwCcCfgVbdJitterNomDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 8),
    _CMediaGwCcCfgVbdJitterNomDelay_Type()
)
cMediaGwCcCfgVbdJitterNomDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterNomDelay.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterNomDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterNomDelay.setDescription("This object specifies the nominal jitter buffer size in VBD (Voice Band Data)")


class _CMediaGwCcCfgVbdJitterMinDelay_Type(Unsigned32):
    """Custom type cMediaGwCcCfgVbdJitterMinDelay based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 135),
    )


_CMediaGwCcCfgVbdJitterMinDelay_Type.__name__ = "Unsigned32"
_CMediaGwCcCfgVbdJitterMinDelay_Object = MibTableColumn
cMediaGwCcCfgVbdJitterMinDelay = _CMediaGwCcCfgVbdJitterMinDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 9),
    _CMediaGwCcCfgVbdJitterMinDelay_Type()
)
cMediaGwCcCfgVbdJitterMinDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterMinDelay.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterMinDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cMediaGwCcCfgVbdJitterMinDelay.setDescription("This object specifies the nominal jitter buffer size in VBD (Voice Band Data)")


class _CMediaGwCcCfgDefaultTonePlanId_Type(CVoiceTonePlanIndex):
    """Custom type cMediaGwCcCfgDefaultTonePlanId based on CVoiceTonePlanIndex"""
    defaultValue = 1


_CMediaGwCcCfgDefaultTonePlanId_Type.__name__ = "CVoiceTonePlanIndex"
_CMediaGwCcCfgDefaultTonePlanId_Object = MibTableColumn
cMediaGwCcCfgDefaultTonePlanId = _CMediaGwCcCfgDefaultTonePlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 10),
    _CMediaGwCcCfgDefaultTonePlanId_Type()
)
cMediaGwCcCfgDefaultTonePlanId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgDefaultTonePlanId.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgDefaultTonePlanId.setDescription("This object specifies the default tone plan index (the value of cvtcTonePlanId) for the media gateway.")


class _CMediaGwCcCfgDescrInfoEnabled_Type(TruthValue):
    """Custom type cMediaGwCcCfgDescrInfoEnabled based on TruthValue"""
    defaultValue = 2


_CMediaGwCcCfgDescrInfoEnabled_Type.__name__ = "TruthValue"
_CMediaGwCcCfgDescrInfoEnabled_Object = MibTableColumn
cMediaGwCcCfgDescrInfoEnabled = _CMediaGwCcCfgDescrInfoEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 11),
    _CMediaGwCcCfgDescrInfoEnabled_Type()
)
cMediaGwCcCfgDescrInfoEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgDescrInfoEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgDescrInfoEnabled.setDescription("This object specifies whether the media gateway supports descriptive suffix of the name schema for terminations. There are two parts in name schema of termination, prefix and suffix. For example the name schema for a DS (Digital Subscriber) termination, can be 'DS/OC3_2/DS1_6/DS0_24'. It represents DS type termination in 2nd OC3 line, 6th DS1 and 24th DS0 channel. In this example, 'DS' is the prefix, 'OC3_2/DS1_6/DS0_24' is the suffix. The name schema in above example has a descriptive suffix. The non-descriptive suffix for the same termination is '2/6/24' and name schema becomes 'DS/2/6/24'. This object can not be modified if there is any termination existing in the media gateway.")


class _CMediaGwCcCfgDsNamePrefix_Type(SnmpAdminString):
    """Custom type cMediaGwCcCfgDsNamePrefix based on SnmpAdminString"""
    defaultHexValue = "4453"

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CMediaGwCcCfgDsNamePrefix_Type.__name__ = "SnmpAdminString"
_CMediaGwCcCfgDsNamePrefix_Object = MibTableColumn
cMediaGwCcCfgDsNamePrefix = _CMediaGwCcCfgDsNamePrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 12),
    _CMediaGwCcCfgDsNamePrefix_Type()
)
cMediaGwCcCfgDsNamePrefix.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgDsNamePrefix.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgDsNamePrefix.setDescription("This object specifies the prefix of the name schema for DS (Digital Subscriber) terminations. The value of this object must be unique among the following objects: cMediaGwCcCfgDsNamePrefix cMediaGwCcCfgRtpNamePrefix cMediaGwCcCfgAal2SvcNamePrefix cMediaGwCcCfgAal2SvcNamePrefix cMediaGwCcCfgDefRtpNamePrefix This object can not be modified when there is any DS termination existing in the media gateway. It is default to 'DS'.")


class _CMediaGwCcCfgRtpNamePrefix_Type(SnmpAdminString):
    """Custom type cMediaGwCcCfgRtpNamePrefix based on SnmpAdminString"""
    defaultHexValue = "525450"

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CMediaGwCcCfgRtpNamePrefix_Type.__name__ = "SnmpAdminString"
_CMediaGwCcCfgRtpNamePrefix_Object = MibTableColumn
cMediaGwCcCfgRtpNamePrefix = _CMediaGwCcCfgRtpNamePrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 13),
    _CMediaGwCcCfgRtpNamePrefix_Type()
)
cMediaGwCcCfgRtpNamePrefix.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgRtpNamePrefix.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgRtpNamePrefix.setDescription("This object specifies the prefix of the name schema for RTP (Real-Time Transport Protocol) terminations. The value of this object must be unique among the following objects: cMediaGwCcCfgDsNamePrefix cMediaGwCcCfgRtpNamePrefix cMediaGwCcCfgAal2SvcNamePrefix cMediaGwCcCfgAal2SvcNamePrefix cMediaGwCcCfgDefRtpNamePrefix This object can not be modified when there is any RTP termination type existing in the media gateway. It is default to 'RTP'.")


class _CMediaGwCcCfgAal1SvcNamePrefix_Type(SnmpAdminString):
    """Custom type cMediaGwCcCfgAal1SvcNamePrefix based on SnmpAdminString"""
    defaultHexValue = "41414C312F535643"

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CMediaGwCcCfgAal1SvcNamePrefix_Type.__name__ = "SnmpAdminString"
_CMediaGwCcCfgAal1SvcNamePrefix_Object = MibTableColumn
cMediaGwCcCfgAal1SvcNamePrefix = _CMediaGwCcCfgAal1SvcNamePrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 14),
    _CMediaGwCcCfgAal1SvcNamePrefix_Type()
)
cMediaGwCcCfgAal1SvcNamePrefix.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgAal1SvcNamePrefix.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgAal1SvcNamePrefix.setDescription("This object specifies the prefix of the name schema for voice over AAL1 SVC (Switched Virtual Circuit) terminations. The value of this object must be unique among the following objects: cMediaGwCcCfgDsNamePrefix cMediaGwCcCfgRtpNamePrefix cMediaGwCcCfgAal2SvcNamePrefix cMediaGwCcCfgAal2SvcNamePrefix cMediaGwCcCfgDefRtpNamePrefix This object can not be modified when there is any AAL1 SVC termination type existing in the media gateway. It is default to 'AAL1/SVC'.")


class _CMediaGwCcCfgAal2SvcNamePrefix_Type(SnmpAdminString):
    """Custom type cMediaGwCcCfgAal2SvcNamePrefix based on SnmpAdminString"""
    defaultHexValue = "41414C322F535643"

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CMediaGwCcCfgAal2SvcNamePrefix_Type.__name__ = "SnmpAdminString"
_CMediaGwCcCfgAal2SvcNamePrefix_Object = MibTableColumn
cMediaGwCcCfgAal2SvcNamePrefix = _CMediaGwCcCfgAal2SvcNamePrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 15),
    _CMediaGwCcCfgAal2SvcNamePrefix_Type()
)
cMediaGwCcCfgAal2SvcNamePrefix.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgAal2SvcNamePrefix.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgAal2SvcNamePrefix.setDescription("This object specifies the prefix of the name schema for voice over AAL2 SVC (Switched Virtual Circuit) terminations. The value of this object must be unique among the following objects: cMediaGwCcCfgDsNamePrefix cMediaGwCcCfgRtpNamePrefix cMediaGwCcCfgAal2SvcNamePrefix cMediaGwCcCfgAal2SvcNamePrefix cMediaGwCcCfgDefRtpNamePrefix This object can not be modified when there is any AAL2 SVC termination type existing in the media gateway. It is default to 'AAL2/SVC'.")


class _CMediaGwCcCfgClusterEnabled_Type(Integer32):
    """Custom type cMediaGwCcCfgClusterEnabled based on Integer32"""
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
        *(("disabled", 1),
          ("enabled", 2),
          ("conditionalEnabled", 3))
    )


_CMediaGwCcCfgClusterEnabled_Type.__name__ = "Integer32"
_CMediaGwCcCfgClusterEnabled_Object = MibTableColumn
cMediaGwCcCfgClusterEnabled = _CMediaGwCcCfgClusterEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 16),
    _CMediaGwCcCfgClusterEnabled_Type()
)
cMediaGwCcCfgClusterEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgClusterEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgClusterEnabled.setDescription("This object specifies the condition of the cluster generation in the call control. A cluster is a group of endpoints that share a particular bearer possibility for connections among each other. disabled(1) - The generation of the cluster attribute is disabled. enabled(2) - Unconditionally generate the cluster attribute. conditionalEnabled(3) - The generation of the cluster attribute is upon MGC request. ")


class _CMediaGwCcCfgDefBearerTraffic_Type(Integer32):
    """Custom type cMediaGwCcCfgDefBearerTraffic based on Integer32"""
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
        *(("ipPvcAal5", 1),
          ("atmPvcAal2", 2),
          ("atmSvcAal2", 3),
          ("atmSvcAal1", 4))
    )


_CMediaGwCcCfgDefBearerTraffic_Type.__name__ = "Integer32"
_CMediaGwCcCfgDefBearerTraffic_Object = MibTableColumn
cMediaGwCcCfgDefBearerTraffic = _CMediaGwCcCfgDefBearerTraffic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 17),
    _CMediaGwCcCfgDefBearerTraffic_Type()
)
cMediaGwCcCfgDefBearerTraffic.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgDefBearerTraffic.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgDefBearerTraffic.setDescription("This object specifies the combination of the network type (IP/ATM), virtual circuit type (PVC/SVC) and ATM adaptation layer type (AAL1/AAL2/AAL5) for the connection used in transporting bearer traffic. ipPvcAal5 (1) - The bearer traffic is transported in IP network, through Permanent Virtual Circuit(PVC) over AAL5 adaptation layer. atmPvcAal2 (2) - The bearer traffic is transported in ATM network, through Permanent Virtual Circuit(PVC) over AAL2 adaptation layer. atmSvcAal2 (3) - The bearer traffic is transported in ATM network, through Switching Virtual Circuit(SVC) over AAL2 adaptation layer. atmSvcAal1 (4) - The bearer traffic is transported in ATM network, through Switching Virtual Circuit(SVC) over AAL1 adaptation layer. In MGCP, if the call agent specifies the bear traffic type in the local connection options (CRCX request), configuration of this object will have no effect, otherwise the value of this object will be used when media gateway sending CRCX response.")


class _CMediaGwCcCfgDefRtpNamePrefix_Type(SnmpAdminString):
    """Custom type cMediaGwCcCfgDefRtpNamePrefix based on SnmpAdminString"""
    defaultHexValue = "544757525450"

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CMediaGwCcCfgDefRtpNamePrefix_Type.__name__ = "SnmpAdminString"
_CMediaGwCcCfgDefRtpNamePrefix_Object = MibTableColumn
cMediaGwCcCfgDefRtpNamePrefix = _CMediaGwCcCfgDefRtpNamePrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 1, 7, 1, 18),
    _CMediaGwCcCfgDefRtpNamePrefix_Type()
)
cMediaGwCcCfgDefRtpNamePrefix.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMediaGwCcCfgDefRtpNamePrefix.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwCcCfgDefRtpNamePrefix.setDescription("This object specifies the prefix of the name schema for default RTP terminations. The value of this object must be unique among the following objects: cMediaGwCcCfgDsNamePrefix cMediaGwCcCfgRtpNamePrefix cMediaGwCcCfgAal1SvcNamePrefix cMediaGwCcCfgAal2SvcNamePrefix It is defaulted to 'TGWRTP'.")
_CMediaGwStats_ObjectIdentity = ObjectIdentity
cMediaGwStats = _CMediaGwStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 2)
)
_CMediaGwRscStatsTable_Object = MibTable
cMediaGwRscStatsTable = _CMediaGwRscStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cMediaGwRscStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwRscStatsTable.setDescription("This table stores the gateway resource statistics information. ")
_CMediaGwRscStatsEntry_Object = MibTableRow
cMediaGwRscStatsEntry = _CMediaGwRscStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 2, 1, 1)
)
cMediaGwRscStatsEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwRscStatsIndex"),
)
if mibBuilder.loadTexts:
    cMediaGwRscStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwRscStatsEntry.setDescription("Each entry stores the statistics information for a specific resource. ")


class _CmgwRscStatsIndex_Type(Integer32):
    """Custom type cmgwRscStatsIndex based on Integer32"""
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
              17)
        )
    )
    namedValues = NamedValues(
        *(("cpu", 1),
          ("staticmemory", 2),
          ("dynamicmemory", 3),
          ("sysmemory", 4),
          ("commbuffer", 5),
          ("msgq", 6),
          ("atmq", 7),
          ("svccongestion", 8),
          ("rsvpq", 9),
          ("dspq", 10),
          ("h248congestion", 11),
          ("callpersec", 12),
          ("smallipcbuffer", 13),
          ("mediumipcbuffer", 14),
          ("largeipcbuffer", 15),
          ("hugeipcbuffer", 16),
          ("mblkipcbuffer", 17))
    )


_CmgwRscStatsIndex_Type.__name__ = "Integer32"
_CmgwRscStatsIndex_Object = MibTableColumn
cmgwRscStatsIndex = _CmgwRscStatsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 2, 1, 1, 1),
    _CmgwRscStatsIndex_Type()
)
cmgwRscStatsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmgwRscStatsIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmgwRscStatsIndex.setDescription("An index that uniquely identifies a specific gateway resource. ")
_CmgwRscMaximumUtilization_Type = Gauge32
_CmgwRscMaximumUtilization_Object = MibTableColumn
cmgwRscMaximumUtilization = _CmgwRscMaximumUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 2, 1, 1, 2),
    _CmgwRscMaximumUtilization_Type()
)
cmgwRscMaximumUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwRscMaximumUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cmgwRscMaximumUtilization.setDescription("This object indicates the maximum utilization of the resource over the interval specified by the 'cmgwRscSinceLastReset'. ")
_CmgwRscMinimumUtilization_Type = Gauge32
_CmgwRscMinimumUtilization_Object = MibTableColumn
cmgwRscMinimumUtilization = _CmgwRscMinimumUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 2, 1, 1, 3),
    _CmgwRscMinimumUtilization_Type()
)
cmgwRscMinimumUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwRscMinimumUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cmgwRscMinimumUtilization.setDescription("This object indicates the minimum utilization of the resource over the interval specified by the 'cmgwRscSinceLastReset'. ")
_CmgwRscAverageUtilization_Type = Gauge32
_CmgwRscAverageUtilization_Object = MibTableColumn
cmgwRscAverageUtilization = _CmgwRscAverageUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 2, 1, 1, 4),
    _CmgwRscAverageUtilization_Type()
)
cmgwRscAverageUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwRscAverageUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cmgwRscAverageUtilization.setDescription("This object indicates the average utilization of the resource over the interval specified by the 'cmgwRscSinceLastReset'. ")
_CmgwRscSinceLastReset_Type = Unsigned32
_CmgwRscSinceLastReset_Object = MibTableColumn
cmgwRscSinceLastReset = _CmgwRscSinceLastReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 1, 2, 1, 1, 5),
    _CmgwRscSinceLastReset_Type()
)
cmgwRscSinceLastReset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmgwRscSinceLastReset.setStatus("current")
if mibBuilder.loadTexts:
    cmgwRscSinceLastReset.setUnits("seconds")
if mibBuilder.loadTexts:
    cmgwRscSinceLastReset.setDescription("The elapsed time (in seconds) from the last periodic reset. The following objects are reset at the last reset: 'cmgwRscMaximumUtilization' 'cmgwRscMinimumUtilization' 'cmgwRscAverageUtilization' ")
_CMediaGwMIBConformance_ObjectIdentity = ObjectIdentity
cMediaGwMIBConformance = _CMediaGwMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2)
)
_CMediaGwMIBCompliances_ObjectIdentity = ObjectIdentity
cMediaGwMIBCompliances = _CMediaGwMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 1)
)
_CMediaGwMIBGroups_ObjectIdentity = ObjectIdentity
cMediaGwMIBGroups = _CMediaGwMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2)
)

# Managed Objects groups

cMediaGwGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 1)
)
cMediaGwGroup.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwDomainName"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwPhysicalIndex"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwServiceState"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwAdminState"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwGraceTime"))
)
if mibBuilder.loadTexts:
    cMediaGwGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMediaGwGroup.setDescription("This group contains objects that apply to the media gateway configuration table.")

cmgwSignalProtocolGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 2)
)
cmgwSignalProtocolGroup.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocol"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolVersion"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolPort"))
)
if mibBuilder.loadTexts:
    cmgwSignalProtocolGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmgwSignalProtocolGroup.setDescription("A collection of objects providing signaling protocol information a media gateway.")

cmgwDomainNameGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 3)
)
cmgwDomainNameGroup.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwConfigDomainNameEntity"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwConfigDomainName"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwConfigDomainNameRowStatus"))
)
if mibBuilder.loadTexts:
    cmgwDomainNameGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmgwDomainNameGroup.setDescription("A collection of objects providing DNS name configuration for a media gateway.")

cMediaGwIpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 4)
)
cMediaGwIpGroup.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwIpConfigIfIndex"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwIpConfigVpi"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwIpConfigVci"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwIpConfigAddrType"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwIpConfigAddress"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwIpConfigSubnetMask"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwIpConfigDefaultGwIp"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwIpConfigForRemoteMapping"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwIpConfigRowStatus"))
)
if mibBuilder.loadTexts:
    cMediaGwIpGroup.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwIpGroup.setDescription("A collection of objects providing IP address configuration for a media gateway.")

cmgwDnsIpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 5)
)
cmgwDnsIpGroup.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsDomainName"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsIp"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsIpType"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsIpRowStatus"))
)
if mibBuilder.loadTexts:
    cmgwDnsIpGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmgwDnsIpGroup.setDescription("A collection of objects providing DSN name server IP address configuration for a media gateway.")

cmgwLifGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 6)
)
cmgwLifGroup.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwLifPvcCount"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwLifVoiceIfCount"))
)
if mibBuilder.loadTexts:
    cmgwLifGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmgwLifGroup.setDescription("A collection of objects providing LIF(logical interface) information for a media gateway.")

cmgwCallControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 7)
)
cmgwCallControlGroup.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgControlTos"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgBearerTos"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgNtePayload"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgNsePayload"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgNseRespTimer"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterDelayMode"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterMaxDelay"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterNomDelay"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterMinDelay"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDefaultTonePlanId"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDescrInfoEnabled"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDsNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgRtpNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgAal1SvcNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgAal2SvcNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgClusterEnabled"))
)
if mibBuilder.loadTexts:
    cmgwCallControlGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmgwCallControlGroup.setDescription("A collection of objects providing general call control information in a media gateway.")

cMediaGwGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 8)
)
cMediaGwGroupRev1.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwDomainName"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwPhysicalIndex"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwServiceState"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwAdminState"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwGraceTime"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwVtMappingMode"))
)
if mibBuilder.loadTexts:
    cMediaGwGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwGroupRev1.setDescription("This group replaces cMediaGwGroup. It contains objects that apply to the media gateway configuration table.")

cmgwCallControlGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 9)
)
cmgwCallControlGroupRev1.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgControlTos"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgBearerTos"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgNtePayload"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgNsePayload"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgNseRespTimer"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterDelayMode"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterMaxDelay"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterNomDelay"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterMinDelay"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDefaultTonePlanId"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDescrInfoEnabled"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDsNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgRtpNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgAal1SvcNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgAal2SvcNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgClusterEnabled"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDefBearerTraffic"))
)
if mibBuilder.loadTexts:
    cmgwCallControlGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cmgwCallControlGroupRev1.setDescription("This group replaces cmgwCallControlGroup. It contains the objects providing general call control information in a media gateway.")

cmgwSignalProtocolGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 10)
)
cmgwSignalProtocolGroupRev1.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocol"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolVersion"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolPort"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalMgcProtocolPort"))
)
if mibBuilder.loadTexts:
    cmgwSignalProtocolGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmgwSignalProtocolGroupRev1.setDescription("This group replaces cmgwSignalProtocolGroup. It contains the objects providing signaling protocol information a media gateway.")

cmgwSignalProtocolGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 11)
)
cmgwSignalProtocolGroupRev2.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocol"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolVersion"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolPort"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalMgcProtocolPort"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolPreference"))
)
if mibBuilder.loadTexts:
    cmgwSignalProtocolGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalProtocolGroupRev2.setDescription("This group replaces cmgwSignalProtocolGroupRev1. It contains the objects providing signaling protocol information a media gateway.")

cmgwSignalProtocolGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 12)
)
cmgwSignalProtocolGroupRev3.setObjects(
    ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolConfigVer")
)
if mibBuilder.loadTexts:
    cmgwSignalProtocolGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    cmgwSignalProtocolGroupRev3.setDescription("Additional objects for cmgwSignalProtocolGroupRev2.")

cMediaGwRscStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 13)
)
cMediaGwRscStatsGroup.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwRscMaximumUtilization"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwRscMinimumUtilization"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwRscAverageUtilization"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwRscSinceLastReset"))
)
if mibBuilder.loadTexts:
    cMediaGwRscStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwRscStatsGroup.setDescription("This group includes gateway resource statistics information. ")

cMediaGwGroupExtra = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 14)
)
cMediaGwGroupExtra.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwSrcFilterEnabled"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwLawInterceptEnabled"))
)
if mibBuilder.loadTexts:
    cMediaGwGroupExtra.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwGroupExtra.setDescription("Additional objects for cMediaGwGroupRev1.")

cmgwCallControlGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 15)
)
cmgwCallControlGroupRev2.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgControlTos"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgBearerTos"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgNtePayload"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgNsePayload"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgNseRespTimer"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterDelayMode"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterMaxDelay"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterNomDelay"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgVbdJitterMinDelay"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDefaultTonePlanId"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDescrInfoEnabled"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDsNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgRtpNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgAal1SvcNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgAal2SvcNamePrefix"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgClusterEnabled"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDefBearerTraffic"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwCcCfgDefRtpNamePrefix"))
)
if mibBuilder.loadTexts:
    cmgwCallControlGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cmgwCallControlGroupRev2.setDescription("This group replaces cmgwCallControlGroup. It contains the objects providing general call control information in a media gateway.")

cMediaGwGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 2, 16)
)
cMediaGwGroupRev2.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cmgwDomainName"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwPhysicalIndex"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwServiceState"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwAdminState"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwGraceTime"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwVtMappingMode"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwV23Enabled"))
)
if mibBuilder.loadTexts:
    cMediaGwGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cMediaGwGroupRev2.setDescription("Additional object cmgwV23Enabled in CMediaGwEntry Table.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cMediaGwMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 1, 1)
)
cMediaGwMIBCompliance.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDomainNameGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwLifGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwCallControlGroup"))
)
if mibBuilder.loadTexts:
    cMediaGwMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cMediaGwMIBCompliance.setDescription("The compliance statement for the SNMP entities which implement Media Gateway MIB. This has been replaced by cMediaGwMIBComplianceRev1")

cMediaGwMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 1, 2)
)
cMediaGwMIBComplianceRev1.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwGroupRev1"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolGroupRev1"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDomainNameGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwLifGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwCallControlGroupRev1"))
)
if mibBuilder.loadTexts:
    cMediaGwMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cMediaGwMIBComplianceRev1.setDescription("The compliance statement for the SNMP entities which implement Media Gateway MIB. This has been replaced by cMediaGwMIBComplianceRev2.")

cMediaGwMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 1, 3)
)
cMediaGwMIBComplianceRev2.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwGroupRev1"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolGroupRev2"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDomainNameGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwLifGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwCallControlGroupRev1"))
)
if mibBuilder.loadTexts:
    cMediaGwMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cMediaGwMIBComplianceRev2.setDescription("The compliance statement for the SNMP entities which implement Media Gateway MIB.")

cMediaGwMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 1, 4)
)
cMediaGwMIBComplianceRev3.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwGroupRev1"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwGroupExtra"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolGroupRev2"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolGroupRev3"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDomainNameGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwLifGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwCallControlGroupRev1"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwRscStatsGroup"))
)
if mibBuilder.loadTexts:
    cMediaGwMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cMediaGwMIBComplianceRev3.setDescription("The compliance statement for the SNMP entities which implement Media Gateway MIB.")

cMediaGwMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 1, 5)
)
cMediaGwMIBComplianceRev4.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwGroupRev1"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwGroupExtra"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolGroupRev2"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolGroupRev3"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDomainNameGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwLifGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwCallControlGroupRev2"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwRscStatsGroup"))
)
if mibBuilder.loadTexts:
    cMediaGwMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cMediaGwMIBComplianceRev4.setDescription("The compliance statement for the SNMP entities which implement Media Gateway MIB.")

cMediaGwMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 324, 2, 1, 6)
)
cMediaGwMIBComplianceRev5.setObjects(
      *(("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwGroupRev1"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwGroupExtra"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwGroupRev2"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolGroupRev2"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwSignalProtocolGroupRev3"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDomainNameGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwDnsIpGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwLifGroup"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cmgwCallControlGroupRev2"),
        ("CISCO-MEDIA-GATEWAY-MIB", "cMediaGwRscStatsGroup"))
)
if mibBuilder.loadTexts:
    cMediaGwMIBComplianceRev5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cMediaGwMIBComplianceRev5.setDescription("The compliance statement for the SNMP entities which implement Media Gateway MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MEDIA-GATEWAY-MIB",
    **{"CGwServiceState": CGwServiceState,
       "CGwAdminState": CGwAdminState,
       "GatewayLifNumber": GatewayLifNumber,
       "CVoiceTonePlanIndex": CVoiceTonePlanIndex,
       "CVoiceTonePlanIndexOrZero": CVoiceTonePlanIndexOrZero,
       "CCallControlProfileIndex": CCallControlProfileIndex,
       "CCallControlProfileIndexOrZero": CCallControlProfileIndexOrZero,
       "CCallControlJitterDelayMode": CCallControlJitterDelayMode,
       "ciscoMediaGatewayMIB": ciscoMediaGatewayMIB,
       "ciscoMediaGatewayMIBNotifs": ciscoMediaGatewayMIBNotifs,
       "ciscoMediaGatewayMIBObjects": ciscoMediaGatewayMIBObjects,
       "cMediaGwConfig": cMediaGwConfig,
       "cMediaGwTable": cMediaGwTable,
       "cMediaGwEntry": cMediaGwEntry,
       "cmgwIndex": cmgwIndex,
       "cmgwDomainName": cmgwDomainName,
       "cmgwPhysicalIndex": cmgwPhysicalIndex,
       "cmgwServiceState": cmgwServiceState,
       "cmgwAdminState": cmgwAdminState,
       "cmgwGraceTime": cmgwGraceTime,
       "cmgwVtMappingMode": cmgwVtMappingMode,
       "cmgwSrcFilterEnabled": cmgwSrcFilterEnabled,
       "cmgwLawInterceptEnabled": cmgwLawInterceptEnabled,
       "cmgwV23Enabled": cmgwV23Enabled,
       "cmgwSignalProtocolTable": cmgwSignalProtocolTable,
       "cmgwSignalProtocolEntry": cmgwSignalProtocolEntry,
       "cmgwSignalProtocolIndex": cmgwSignalProtocolIndex,
       "cmgwSignalProtocol": cmgwSignalProtocol,
       "cmgwSignalProtocolVersion": cmgwSignalProtocolVersion,
       "cmgwSignalProtocolPort": cmgwSignalProtocolPort,
       "cmgwSignalMgcProtocolPort": cmgwSignalMgcProtocolPort,
       "cmgwSignalProtocolPreference": cmgwSignalProtocolPreference,
       "cmgwSignalProtocolConfigVer": cmgwSignalProtocolConfigVer,
       "cMediaGwIpConfigTable": cMediaGwIpConfigTable,
       "cMediaGwIpConfigEntry": cMediaGwIpConfigEntry,
       "cmgwIpConfigIndex": cmgwIpConfigIndex,
       "cmgwIpConfigIfIndex": cmgwIpConfigIfIndex,
       "cmgwIpConfigVpi": cmgwIpConfigVpi,
       "cmgwIpConfigVci": cmgwIpConfigVci,
       "cmgwIpConfigAddrType": cmgwIpConfigAddrType,
       "cmgwIpConfigAddress": cmgwIpConfigAddress,
       "cmgwIpConfigSubnetMask": cmgwIpConfigSubnetMask,
       "cmgwIpConfigDefaultGwIp": cmgwIpConfigDefaultGwIp,
       "cmgwIpConfigForRemoteMapping": cmgwIpConfigForRemoteMapping,
       "cmgwIpConfigRowStatus": cmgwIpConfigRowStatus,
       "cMediaGwDomainNameConfigTable": cMediaGwDomainNameConfigTable,
       "cMediaGwDomainNameConfigEntry": cMediaGwDomainNameConfigEntry,
       "cmgwConfigDomainNameIndex": cmgwConfigDomainNameIndex,
       "cmgwConfigDomainNameEntity": cmgwConfigDomainNameEntity,
       "cmgwConfigDomainName": cmgwConfigDomainName,
       "cmgwConfigDomainNameRowStatus": cmgwConfigDomainNameRowStatus,
       "cMediaGwDnsIpConfigTable": cMediaGwDnsIpConfigTable,
       "cMediaGwDnsIpConfigEntry": cMediaGwDnsIpConfigEntry,
       "cmgwDnsIpIndex": cmgwDnsIpIndex,
       "cmgwDnsDomainName": cmgwDnsDomainName,
       "cmgwDnsIpType": cmgwDnsIpType,
       "cmgwDnsIp": cmgwDnsIp,
       "cmgwDnsIpRowStatus": cmgwDnsIpRowStatus,
       "cmgwLifTable": cmgwLifTable,
       "cmgwLifEntry": cmgwLifEntry,
       "cmgwLifNumber": cmgwLifNumber,
       "cmgwLifPvcCount": cmgwLifPvcCount,
       "cmgwLifVoiceIfCount": cmgwLifVoiceIfCount,
       "cMediaGwCallControlConfigTable": cMediaGwCallControlConfigTable,
       "cMediaGwCallControlConfigEntry": cMediaGwCallControlConfigEntry,
       "cMediaGwCcCfgControlTos": cMediaGwCcCfgControlTos,
       "cMediaGwCcCfgBearerTos": cMediaGwCcCfgBearerTos,
       "cMediaGwCcCfgNtePayload": cMediaGwCcCfgNtePayload,
       "cMediaGwCcCfgNsePayload": cMediaGwCcCfgNsePayload,
       "cMediaGwCcCfgNseRespTimer": cMediaGwCcCfgNseRespTimer,
       "cMediaGwCcCfgVbdJitterDelayMode": cMediaGwCcCfgVbdJitterDelayMode,
       "cMediaGwCcCfgVbdJitterMaxDelay": cMediaGwCcCfgVbdJitterMaxDelay,
       "cMediaGwCcCfgVbdJitterNomDelay": cMediaGwCcCfgVbdJitterNomDelay,
       "cMediaGwCcCfgVbdJitterMinDelay": cMediaGwCcCfgVbdJitterMinDelay,
       "cMediaGwCcCfgDefaultTonePlanId": cMediaGwCcCfgDefaultTonePlanId,
       "cMediaGwCcCfgDescrInfoEnabled": cMediaGwCcCfgDescrInfoEnabled,
       "cMediaGwCcCfgDsNamePrefix": cMediaGwCcCfgDsNamePrefix,
       "cMediaGwCcCfgRtpNamePrefix": cMediaGwCcCfgRtpNamePrefix,
       "cMediaGwCcCfgAal1SvcNamePrefix": cMediaGwCcCfgAal1SvcNamePrefix,
       "cMediaGwCcCfgAal2SvcNamePrefix": cMediaGwCcCfgAal2SvcNamePrefix,
       "cMediaGwCcCfgClusterEnabled": cMediaGwCcCfgClusterEnabled,
       "cMediaGwCcCfgDefBearerTraffic": cMediaGwCcCfgDefBearerTraffic,
       "cMediaGwCcCfgDefRtpNamePrefix": cMediaGwCcCfgDefRtpNamePrefix,
       "cMediaGwStats": cMediaGwStats,
       "cMediaGwRscStatsTable": cMediaGwRscStatsTable,
       "cMediaGwRscStatsEntry": cMediaGwRscStatsEntry,
       "cmgwRscStatsIndex": cmgwRscStatsIndex,
       "cmgwRscMaximumUtilization": cmgwRscMaximumUtilization,
       "cmgwRscMinimumUtilization": cmgwRscMinimumUtilization,
       "cmgwRscAverageUtilization": cmgwRscAverageUtilization,
       "cmgwRscSinceLastReset": cmgwRscSinceLastReset,
       "cMediaGwMIBConformance": cMediaGwMIBConformance,
       "cMediaGwMIBCompliances": cMediaGwMIBCompliances,
       "cMediaGwMIBCompliance": cMediaGwMIBCompliance,
       "cMediaGwMIBComplianceRev1": cMediaGwMIBComplianceRev1,
       "cMediaGwMIBComplianceRev2": cMediaGwMIBComplianceRev2,
       "cMediaGwMIBComplianceRev3": cMediaGwMIBComplianceRev3,
       "cMediaGwMIBComplianceRev4": cMediaGwMIBComplianceRev4,
       "cMediaGwMIBComplianceRev5": cMediaGwMIBComplianceRev5,
       "cMediaGwMIBGroups": cMediaGwMIBGroups,
       "cMediaGwGroup": cMediaGwGroup,
       "cmgwSignalProtocolGroup": cmgwSignalProtocolGroup,
       "cmgwDomainNameGroup": cmgwDomainNameGroup,
       "cMediaGwIpGroup": cMediaGwIpGroup,
       "cmgwDnsIpGroup": cmgwDnsIpGroup,
       "cmgwLifGroup": cmgwLifGroup,
       "cmgwCallControlGroup": cmgwCallControlGroup,
       "cMediaGwGroupRev1": cMediaGwGroupRev1,
       "cmgwCallControlGroupRev1": cmgwCallControlGroupRev1,
       "cmgwSignalProtocolGroupRev1": cmgwSignalProtocolGroupRev1,
       "cmgwSignalProtocolGroupRev2": cmgwSignalProtocolGroupRev2,
       "cmgwSignalProtocolGroupRev3": cmgwSignalProtocolGroupRev3,
       "cMediaGwRscStatsGroup": cMediaGwRscStatsGroup,
       "cMediaGwGroupExtra": cMediaGwGroupExtra,
       "cmgwCallControlGroupRev2": cmgwCallControlGroupRev2,
       "cMediaGwGroupRev2": cMediaGwGroupRev2}
)
