# SNMP MIB module (CISCO-TM) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TM.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:09:36 2026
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

(ciscoDomains,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoDomains")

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

ciscoTransportMappings = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 1)
)
if mibBuilder.loadTexts:
    ciscoTransportMappings.setRevisions(
        ("2001-08-23 16:00",
         "2000-06-21 16:00")
    )
if mibBuilder.loadTexts:
    ciscoTransportMappings.setLastUpdated("200108231600Z")
if mibBuilder.loadTexts:
    ciscoTransportMappings.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTransportMappings.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTransportMappings.setDescription("Extension of SNMPv2-TM MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



class SnmpUDPVPNAddress(TextualConvention, OctetString):
    status = "current"
    displayHint = "1d.1d.1d.1d/2d/32a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(7, 38),
    )

    if mibBuilder.loadTexts:
        description = "Represents a UDP VPN address: octets contents encoding 1-4 IP-address network-byte order 5-6 UDP-port network-byte order 7..38 VRF name string of (up to 32) octets IP address and port numbers should be represented in binary format. String must contain printable characters."


class SnmpAAL5VCIdentifier(TextualConvention, OctetString):
    status = "current"
    displayHint = "4d/4d/4d"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(12, 12),
    )
    fixed_length = 12

    if mibBuilder.loadTexts:
        description = "Represents a AAL5 VCC: octets contents encoding 1-4 ifIndex network_byte order 5-8 vpi network-byte order 9-12 vci network-byte order ifIndex, vpi and vci should be represented in binary format. ifIndex specifies the value of the ifIndex object associated with the interface supporting the VCC. vpi specifies the value of the VPI (Virtual Path Identifier) associated with the VCC. vci specifies the value of the VCI (Virtual Channel Identifier) associated with the VCC."


class SnmpCNSIdentifier(TextualConvention, OctetString):
    status = "current"
    displayHint = "19a.255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(19, 274),
    )

    if mibBuilder.loadTexts:
        description = "Represents the address that identifies targets in the CNS Event Service Transport mapping. octets contents encoding 1-19 service-field string of (19) octets 20-274 device-id string of (upto 255) octets service-field specifies the type of service (request, response or notifications) and has a fixed length of 19 octets. It also serves the purpose of distinguishing SNMP Message events from other CNS Events. device-id uniquely identifies devices subscribed to the CNS Event Service Bus. device-id may be same as the hostname for the device. The device-id must be separated from the service-field by a '.'. If the device-id is omitted, SnmpCNSIdentifier would contain just the fixed-length (19 octets) service-field. Thus target addresses are CNS Event subjects of the form: <service-field>.<device-id>"


# MIB Managed Objects in the order of their OIDs

_SnmpUDPVPNDomain_ObjectIdentity = ObjectIdentity
snmpUDPVPNDomain = _SnmpUDPVPNDomain_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 1, 1)
)
if mibBuilder.loadTexts:
    snmpUDPVPNDomain.setStatus("current")
if mibBuilder.loadTexts:
    snmpUDPVPNDomain.setReference("RFC 2547: BGP/MPLS VPNs")
if mibBuilder.loadTexts:
    snmpUDPVPNDomain.setDescription("This transport domain is used to specify that particular SNMP messages are to be sent/received over a particular Virtual Private Network (VPN), implemented using MPLS (Multiprotocol Label Switching). The corresponding transport address is of type SnmpUDPVPNAddress. A VPN is defined as a set of sites with a common community of interest. Sites within an MPLS-based VPN often have private addresses which aren't accessible from outside of the VPN, and may be duplicates of private addresses used in other VPNs. To uniquely identify such a private address, it must be associated with a particular VPN routing/forwarding instance, also known as a VRF (VPN Routing and Forwarding table).")
_SnmpAAL5Domain_ObjectIdentity = ObjectIdentity
snmpAAL5Domain = _SnmpAAL5Domain_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 1, 2)
)
if mibBuilder.loadTexts:
    snmpAAL5Domain.setStatus("current")
if mibBuilder.loadTexts:
    snmpAAL5Domain.setDescription("This transport domain is used to specify that particular SNMP messages are to be sent/received over AAL5 transport. The corresponding transport address is of type SnmpAAL5VCIdentifier. An ATM VCC referenced by a SnmpAAL5VCIdentifier must be used only for SNMP packets, and not for any other kind of packets. Care must be taken with the use of this domain because its associated transport address, SnmpAAL5VCIdentifier, contains identifiers which only have local and temporal uniqueness: ifIndex, VPI, VCI. Use of this transport mapping is not recommended, except in circumstances where an IP address is not available and thus a mapping over UDP, such as snmpUDPDomain, can not be used.")
_SnmpCNSDomain_ObjectIdentity = ObjectIdentity
snmpCNSDomain = _SnmpCNSDomain_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 1, 3)
)
if mibBuilder.loadTexts:
    snmpCNSDomain.setStatus("current")
if mibBuilder.loadTexts:
    snmpCNSDomain.setDescription("This transport domain is used for transporting SNMP messages over the CNS Event Service. The corresponding transport addresses are of type SnmpCNSIdentifier. CNS Event service is an event based transport mechanism. Events are published by producers on particular subjects. Consumers listening for these subjects receive the events. Point to point communication is provided on the CNS Event Service by the use of Name Space Mapper Service that uses the device-id, appended at the end of the subject, to locate a specific target. An Event Agent subject used by a SnmpCNSIdentifier must be used only for SNMP events, and not for any other kind of events. Use of this transport mapping is not recommended, except in circumstances where an IP address is not available and thus a mapping over UDP, such as snmpUDPDomain, can not be used.")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TM",
    **{"SnmpUDPVPNAddress": SnmpUDPVPNAddress,
       "SnmpAAL5VCIdentifier": SnmpAAL5VCIdentifier,
       "SnmpCNSIdentifier": SnmpCNSIdentifier,
       "ciscoTransportMappings": ciscoTransportMappings,
       "snmpUDPVPNDomain": snmpUDPVPNDomain,
       "snmpAAL5Domain": snmpAAL5Domain,
       "snmpCNSDomain": snmpCNSDomain}
)
