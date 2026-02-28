# SNMP MIB module (CISCO-QOS-TC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-QOS-TC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:56:02 2026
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

ciscoQosTcMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 573)
)
if mibBuilder.loadTexts:
    ciscoQosTcMIB.setRevisions(
        ("2007-03-05 00:00",
         "2006-09-18 12:00")
    )
if mibBuilder.loadTexts:
    ciscoQosTcMIB.setLastUpdated("200703050000Z")
if mibBuilder.loadTexts:
    ciscoQosTcMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoQosTcMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoQosTcMIB.setDescription("This module defines the textual conventions used within Cisco Qos MIBs.")


# Types definitions


# TEXTUAL-CONVENTIONS



class QosIpPrecedence(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )

    if mibBuilder.loadTexts:
        description = "Indicates the IP precedence."
    if mibBuilder.loadTexts:
        reference = "RFC791 INTERNET PROTOCOL, Chapter 3.1"


class QosQueueNumber(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "An integer indicates a queue number."


class QosThresholdNumber(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "An integer indicates a threshold number."


class QosMplsExpValue(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )

    if mibBuilder.loadTexts:
        description = "An integer indicates a MPLS-EXP (experimental) value."


class QosMutationMapName(TextualConvention, OctetString):
    status = "current"
    displayHint = "99a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 99),
    )

    if mibBuilder.loadTexts:
        description = "An octet string, preferably in human-readable form, describes the name of a mutation map."


class QosMutationMapNameOrEmpty(TextualConvention, OctetString):
    status = "current"
    displayHint = "99a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 99),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the QosMutationMapName convention. The latter defines a non-empty mutation map name. This extension permits the addtional value of empty string."


class QosPolicerType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("microflow", 1),
          ("aggregate", 2))
    )

    if mibBuilder.loadTexts:
        description = "An integer indicating the type of a QoS policer. microflow(1): a microflow policer. aggregate(2): an aggregate policer."


# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-QOS-TC-MIB",
    **{"QosIpPrecedence": QosIpPrecedence,
       "QosQueueNumber": QosQueueNumber,
       "QosThresholdNumber": QosThresholdNumber,
       "QosMplsExpValue": QosMplsExpValue,
       "QosMutationMapName": QosMutationMapName,
       "QosMutationMapNameOrEmpty": QosMutationMapNameOrEmpty,
       "QosPolicerType": QosPolicerType,
       "ciscoQosTcMIB": ciscoQosTcMIB}
)
