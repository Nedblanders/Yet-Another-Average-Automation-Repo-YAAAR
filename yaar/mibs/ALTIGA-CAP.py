# SNMP MIB module (ALTIGA-CAP) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-CAP.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:34 2026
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

(alCapModule,
 altigaCaps) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alCapModule",
    "altigaCaps")

(AgentCapabilities,
 ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "AgentCapabilities",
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

altigaCapModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    altigaCapModule.setRevisions(
        ("2002-09-09 12:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaCapModule.setLastUpdated("200209091200Z")
if mibBuilder.loadTexts:
    altigaCapModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaCapModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaCapModule.setDescription("The Altiga Networks capabilities MIB models counters and objects that are of management interest for networks capabilities. Acronyms The following acronyms are used in this document: DHCP: Dynamic Host Configuration Protocol DNS: Domain Name Service FTP: File Transfer Protocol HTTP: HyperText Transfer Protocol ICMP: Internet Control Message Protocol IP: Internet Protocol L2TP: Layer-2 Tunneling Protocol MIB: Management Information Base PPP: Point-to-Point Protocol PPTP: Point-to-Point Tunneling Protocol SEP: Scalable Encryption Processor SNMP: Simple Network Management Protocol SSL: Secure Sockets Layer TCP: Transmission Control Protocol UDP: User Datagram Protocol ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

altigaBasicAgentRev1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    altigaBasicAgentRev1.setProductRelease("Altiga Agent v1.1")
if mibBuilder.loadTexts:
    altigaBasicAgentRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaBasicAgentRev1.setDescription("Altiga SNMP Agent")

altigaBasicAgent = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 3076, 4, 1)
)
if mibBuilder.loadTexts:
    altigaBasicAgent.setProductRelease("Altiga Agent v1.0")
if mibBuilder.loadTexts:
    altigaBasicAgent.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    altigaBasicAgent.setDescription("Altiga SNMP Agent")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-CAP",
    **{"altigaCapModule": altigaCapModule,
       "altigaBasicAgentRev1": altigaBasicAgentRev1,
       "altigaBasicAgent": altigaBasicAgent}
)
