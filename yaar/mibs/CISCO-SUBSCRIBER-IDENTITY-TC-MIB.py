# SNMP MIB module (CISCO-SUBSCRIBER-IDENTITY-TC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SUBSCRIBER-IDENTITY-TC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:06:10 2026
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

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSubscriberIdentityTcMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 782)
)
if mibBuilder.loadTexts:
    ciscoSubscriberIdentityTcMIB.setRevisions(
        ("2011-12-23 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSubscriberIdentityTcMIB.setLastUpdated("201112230000Z")
if mibBuilder.loadTexts:
    ciscoSubscriberIdentityTcMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSubscriberIdentityTcMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSubscriberIdentityTcMIB.setDescription("This MIB module defines textual conventions describing subscriber session identities. A subscriber session identity consists of data associated with a subscriber session serving as credentials used to determine authority, status, rights, or entitlement to privileges.")


# Types definitions


# TEXTUAL-CONVENTIONS



class SubSessionIdentity(TextualConvention, Integer32):
    status = "current"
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
              22)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("ifIndex", 2),
          ("subscriberLabel", 3),
          ("macAddress", 4),
          ("nativeVrf", 5),
          ("nativeIpAddress", 6),
          ("domainVrf", 7),
          ("domainIpAddress", 8),
          ("pbhk", 9),
          ("remoteId", 10),
          ("circuitId", 11),
          ("nasPort", 12),
          ("domain", 13),
          ("username", 14),
          ("acctSessionId", 15),
          ("dnis", 16),
          ("media", 17),
          ("mlpNegotiated", 18),
          ("protocol", 19),
          ("serviceName", 20),
          ("dhcpClass", 21),
          ("tunnelName", 22))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated integer-value describing a subscriber session identity: 'other' The implementation of the MIB module using this textual convention does not recognize the subscriber session identity. 'ifIndex' The ifIndex assigned to the interface representing the subscriber session. 'subscriberLabel' The arbitrary integer-value assigned by the system to uniquely identify the subscriber session within the scope of the system. 'macAddress' The subscriber's MAC address. 'nativeVrf' The name of the VRF on which the subscriber session originates. 'nativeIpAddress' The IP address assigned to the subscriber session on the customer-facing side of the system. 'domainVrf' The name of the VRF to which the system transfers the subscriber session traffic. 'domainIpAddress' The IP address assigned to the subscriber session on the service-facing side of the system. 'pbhk' The Port-Bundle Host Key (PBHK) uniquely identifying the subscriber session. A PBHK consists of a source IP address and a TCP port number. 'remoteId' The name identifying the 'calling station', access multiplexor, or access switch providing access to the subscriber. 'circuitId' The name identifying the circuit on the 'calling station', access multiplexor, or access switch that provides access to the subscriber. 'nasPort' An octet string identifying the port on the Network Access Server (NAS) that provides access to the subscriber. 'domain' The subscriber's domain name. 'username' The subscriber's username. 'acctSessionId' The subscriber's accounting session identifier. 'dnis' The Dialed Number Identification Service (DNIS) number (or called-party number) dialed by the subscriber. 'media' The type of media providing access to the subscriber. 'mlpNegotiated' Indicates whether the subscriber session was established using multi-link PPP negotiation. 'protocol' The type of protocol providing access to the subscriber. 'dhcpClass' The name of the class matching the DHCP DISCOVER message received from the subscriber. 'serviceName' The name identifying the service associated with the subscriber. 'tunnelName' The name of the VPDN used to carry the subscriber session."


class SubSessionIdentities(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("ifIndex", 0),
          ("subscriberLabel", 1),
          ("macAddress", 2),
          ("nativeVrf", 3),
          ("nativeIpAddress", 4),
          ("domainVrf", 5),
          ("domainIpAddress", 6),
          ("pbhk", 7),
          ("remoteId", 8),
          ("circuitId", 9),
          ("nasPort", 10),
          ("domain", 11),
          ("username", 12),
          ("acctSessionId", 13),
          ("dnis", 14),
          ("media", 15),
          ("mlpNegotiated", 16),
          ("protocol", 17),
          ("serviceName", 18),
          ("dhcpClass", 19),
          ("tunnelName", 20))
    )
    if mibBuilder.loadTexts:
        description = "A bit string describing a set of subscriber session identities: 'ifIndex' The ifIndex assigned to the interface representing the subscriber session. 'subscriberLabel' The arbitrary integer-value assigned by the system to uniquely identify the subscriber session within the scope of the system. 'macAddress' The subscriber's MAC address. 'nativeVrf' The name of the VRF on which the subscriber session originates. 'nativeIpAddress' The IP address assigned to the subscriber session on the customer-facing side of the system. 'domainVrf' The name of the VRF to which the system transfers the subscriber session traffic. 'domainIpAddress' The IP address assigned to the subscriber session on the service-facing side of the system. 'pbhk' The Port-Bundle Host Key (PBHK) uniquely identifying the subscriber session. A PBHK consists of a source IP address and a TCP port number. 'remoteId' The name identifying the 'calling station' or access multiplexor providing access to the subscriber. 'circuitId' The name identifying the circuit on the 'calling station', access multiplexor, or access switch that provides access to the subscriber. 'nasPort' An octet string identifying the port on the Network Access Server (NAS) that provides access to the subscriber. 'domain' The subscriber's domain name. 'username' The subscriber's username. 'dnis' The Dialed Number Identification Service (DNIS) number (or called-party number) dialed by the subscriber. 'acctSessionId' The subscriber's accounting session identifier. 'media' The type of media providing access to the subscriber. 'mlpNegotiated' Indicates whether the subscriber session was established using multi-link PPP negotiation. 'protocol' The type of protocol providing access to the subscriber. 'serviceName' The name identifying the service associated with the subscriber. 'dhcpClass' The name of the class matching the DHCP DISCOVER message received from the subscriber. 'tunnelName' The name of the VPDN used to carry the subscriber session."


class SubscriberLabel(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "x"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A positive integer-value uniquely identifying a subscriber session within the scope of a system. The value '0' is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."


class SubscriberVRF(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value identifying a VRF associated with a subscriber. The semantics of the string-value are the same those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB (RFC-3411). The null string is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class SubscriberPbhk(TextualConvention, OctetString):
    status = "current"
    displayHint = "1x:"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6

    if mibBuilder.loadTexts:
        description = "An octet string specifying a Port-Bundle Host Key (PBHK) identifying a subscriber. The octet string has the following format: Octets Field ------------------------------ 1-4 subscriber IP address 5-6 TCP port number Observe that the subscriber IP address is always an IPv4 address. The value '000000'H is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."


class SubscriberRemoteId(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value identifying the 'calling station', access multiplexor, or access switch providing access to a subscriber. The semantics of the string-value are the same those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB (RFC-3411). The null string is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class SubscriberCircuitId(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value identifying the circuit on the 'calling station', access multiplexor, or access switch that provides access to the subscriber. The semantics of the string-value are the same those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB (RFC-3411). The null string is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class SubscriberNasPort(TextualConvention, OctetString):
    status = "current"
    displayHint = "1x:"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )

    if mibBuilder.loadTexts:
        description = "An octet string identifying port on the Network Access Server (NAS) that provides access to the subscriber. The value '000000'H is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."


class SubscriberDomain(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value specifying the domain associated with a subscriber. The semantics of the string-value are the same those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB (RFC-3411). The null string is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class SubscriberUsername(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value specifying the username identifying a subscriber. The semantics of the string-value are the same those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB (RFC-3411). The null string is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class SubscriberAcctSessionId(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "x"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "An positive, integer-value specifying the accounting session ID assigned to a subscriber. The value '0' is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."


class SubscriberDnis(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value specifying the Dialed Number Identification Service (DNIS) number (or called-party number) dialed by a subscriber. The semantics of the string-value are the same those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB (RFC-3411). The null string is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class SubscriberMediaType(TextualConvention, Integer32):
    status = "current"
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("async", 2),
          ("atm", 3),
          ("ethernet", 4),
          ("ip", 5),
          ("isdn", 6),
          ("mpls", 7),
          ("sync", 8))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated integer-value describing the type of media providing access to the subscriber: 'other' The implementation of the MIB module using this textual convention does not recognize the type of media providing access to the subscriber. 'async' An asynchronous serial line provides access to the subscriber. 'atm' An ATM network provides access to the subscriber. 'ethernet' An Ethernet-based network provides access to the subscriber. 'ip' An IP network provides access to the subscriber. 'isdn' An ISDN line provides access to the subscriber. 'mpls' An MPLS network provides access to the subscriber. 'sync' A synchronous serial line provides access to the subscriber. The value 'other' cannot be written to an instance of an object. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."


class SubscriberProtocolType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("atom", 2),
          ("ip", 3),
          ("psdn", 4),
          ("ppp", 5),
          ("vpdn", 6))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated integer-value describing the type of protocol providing access to the subscriber: 'other' The implementation of the MIB module using this textual convention does not recognize the type of protocol providing access to the subscriber. 'atom' Any Transport over MPLS (AToM) provides access to the subscriber. 'ip' The Internet Protocol (IP) provides access to the subscriber. 'psdn' A Public Switched Data Network (PSDN) provides access to the subscriber. 'ppp' The Point-to-Point Protocol (PPP) provides access to the subscriber. 'vpdn' A Virtual Private Data Network (VPDN) provides access to the subscriber. The value 'other' cannot be written to an instance of an object. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."


class SubscriberDhcpClass(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value specifying the name of the class matching the DHCP DISCOVER message received from the subscriber. The semantics of the string-value are the same those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB (RFC-3411). The null string is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class SubscriberTunnelName(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value specifying the name of the VPDN used to carry a subscriber's session. The semantics of the string-value are the same those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB (RFC-3411). The null string is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class SubscriberLocationName(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value specifying the location associated with a subscriber. The semantics of the string-value are the same those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB (RFC-3411). The null string is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class SubscriberServiceName(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value specifying the subscriber service associated with a subscriber. The semantics of the string-value are the same those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB (RFC-3411). The null string is not a valid value. However, it serves as a convenient value when an instance of an object using this textual convention is not valid."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SUBSCRIBER-IDENTITY-TC-MIB",
    **{"SubSessionIdentity": SubSessionIdentity,
       "SubSessionIdentities": SubSessionIdentities,
       "SubscriberLabel": SubscriberLabel,
       "SubscriberVRF": SubscriberVRF,
       "SubscriberPbhk": SubscriberPbhk,
       "SubscriberRemoteId": SubscriberRemoteId,
       "SubscriberCircuitId": SubscriberCircuitId,
       "SubscriberNasPort": SubscriberNasPort,
       "SubscriberDomain": SubscriberDomain,
       "SubscriberUsername": SubscriberUsername,
       "SubscriberAcctSessionId": SubscriberAcctSessionId,
       "SubscriberDnis": SubscriberDnis,
       "SubscriberMediaType": SubscriberMediaType,
       "SubscriberProtocolType": SubscriberProtocolType,
       "SubscriberDhcpClass": SubscriberDhcpClass,
       "SubscriberTunnelName": SubscriberTunnelName,
       "SubscriberLocationName": SubscriberLocationName,
       "SubscriberServiceName": SubscriberServiceName,
       "ciscoSubscriberIdentityTcMIB": ciscoSubscriberIdentityTcMIB}
)
