# SNMP MIB module (CISCO-TRUSTSEC-POLICY-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TRUSTSEC-POLICY-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:08 2026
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

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

ciscoTrustSecPolicyCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 601)
)
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapability.setRevisions(
        ("2013-05-01 00:00",
         "2013-01-09 00:00",
         "2010-11-16 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapability.setLastUpdated("201305010000Z")
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapability.setDescription("The capabilities description of CISCO-TRUSTSEC-POLICY-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoTrustSecPolicyCapV12R0250SYPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 601, 1)
)
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapV12R0250SYPCat6k.setProductRelease("""\
Cisco IOS 12.2(50)SY on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapV12R0250SYPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapV12R0250SYPCat6k.setDescription("CISCO-TRUSTSEC-POLICY-MIB capabilities.")

ciscoTrustSecPolicyCapV15R0101SYPCat6kSup2T = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 601, 2)
)
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapV15R0101SYPCat6kSup2T.setProductRelease("""\
Cisco IOS 15.1(1)SY on Catalyst 6000/6500
                    series devices with Supervisor 2T present.""")
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapV15R0101SYPCat6kSup2T.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapV15R0101SYPCat6kSup2T.setDescription("CISCO-TRUSTSEC-POLICY-MIB capabilities.")

ciscoTrustSecPolicyCapV15R0101SYPCat6kSup720 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 601, 3)
)
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapV15R0101SYPCat6kSup720.setProductRelease("""\
Cisco IOS 15.1(1)SY on Catalyst 6000/6500
                    series devices with Supervisor 720 present.""")
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapV15R0101SYPCat6kSup720.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecPolicyCapV15R0101SYPCat6kSup720.setDescription("CISCO-TRUSTSEC-POLICY-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TRUSTSEC-POLICY-CAPABILITY",
    **{"ciscoTrustSecPolicyCapability": ciscoTrustSecPolicyCapability,
       "ciscoTrustSecPolicyCapV12R0250SYPCat6k": ciscoTrustSecPolicyCapV12R0250SYPCat6k,
       "ciscoTrustSecPolicyCapV15R0101SYPCat6kSup2T": ciscoTrustSecPolicyCapV15R0101SYPCat6kSup2T,
       "ciscoTrustSecPolicyCapV15R0101SYPCat6kSup720": ciscoTrustSecPolicyCapV15R0101SYPCat6kSup720}
)
