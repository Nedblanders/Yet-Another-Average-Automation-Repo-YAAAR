# SNMP MIB module (ATM-ACCOUNTING-INFORMATION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ATM-ACCOUNTING-INFORMATION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:23 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

atmAccountingInformationMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 18)
)
if mibBuilder.loadTexts:
    atmAccountingInformationMIB.setRevisions(
        ("1997-11-05 00:00",)
    )
if mibBuilder.loadTexts:
    atmAccountingInformationMIB.setLastUpdated("9711050000Z")
if mibBuilder.loadTexts:
    atmAccountingInformationMIB.setOrganization("IETF AToM MIB Working Group")
if mibBuilder.loadTexts:
    atmAccountingInformationMIB.setContactInfo(" Keith McCloghrie Cisco Systems, Inc. 170 West Tasman Drive, San Jose CA 95134-1706. Phone: +1 408 526 5260 Email: kzm@cisco.com")
if mibBuilder.loadTexts:
    atmAccountingInformationMIB.setDescription("The MIB module for identifying items of accounting information which are applicable to ATM connections.")


# Types definitions


# TEXTUAL-CONVENTIONS



class AtmAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(20, 20),
    )

    if mibBuilder.loadTexts:
        description = "The ATM address used by the network entity. The address types are: no address (0 octets), E.164 (8 octets), and NSAP (20 octets). Note: The E.164 address is encoded in BCD format."


# MIB Managed Objects in the order of their OIDs

_AtmAcctngMIBObjects_ObjectIdentity = ObjectIdentity
atmAcctngMIBObjects = _AtmAcctngMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1)
)
_AtmAcctngDataObjects_ObjectIdentity = ObjectIdentity
atmAcctngDataObjects = _AtmAcctngDataObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1)
)
if mibBuilder.loadTexts:
    atmAcctngDataObjects.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngDataObjects.setDescription("This identifier defines a subtree under which various objects are defined such that a set of objects to be collected as ATM accounting data can be specified as a (subtree, list) tuple using this identifier as the subtree.")


class _AtmAcctngConnectionType_Type(Integer32):
    """Custom type atmAcctngConnectionType based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("pvc", 1),
          ("pvp", 2),
          ("svcIncoming", 3),
          ("svcOutgoing", 4),
          ("svpIncoming", 5),
          ("svpOutgoing", 6),
          ("spvcInitiator", 7),
          ("spvcTarget", 8),
          ("spvpInitiator", 9),
          ("spvpTarget", 10))
    )


_AtmAcctngConnectionType_Type.__name__ = "Integer32"
_AtmAcctngConnectionType_Object = MibScalar
atmAcctngConnectionType = _AtmAcctngConnectionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 1),
    _AtmAcctngConnectionType_Type()
)
atmAcctngConnectionType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngConnectionType.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngConnectionType.setDescription("The type of connection.")


class _AtmAcctngCastType_Type(Integer32):
    """Custom type atmAcctngCastType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("p2p", 1),
          ("p2mp", 2))
    )


_AtmAcctngCastType_Type.__name__ = "Integer32"
_AtmAcctngCastType_Object = MibScalar
atmAcctngCastType = _AtmAcctngCastType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 2),
    _AtmAcctngCastType_Type()
)
atmAcctngCastType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngCastType.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngCastType.setDescription("An indication of whether the connection is point-to-point or point-to-multipoint.")
_AtmAcctngIfName_Type = DisplayString
_AtmAcctngIfName_Object = MibScalar
atmAcctngIfName = _AtmAcctngIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 3),
    _AtmAcctngIfName_Type()
)
atmAcctngIfName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngIfName.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngIfName.setDescription("A textual name for the interface on which the data for the connection was collected. If the local SNMP agent supports the object ifName, the value of this object must be identical that of ifName in the conceptual row of the ifTable corresponding to this interface.")
_AtmAcctngIfAlias_Type = DisplayString
_AtmAcctngIfAlias_Object = MibScalar
atmAcctngIfAlias = _AtmAcctngIfAlias_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 4),
    _AtmAcctngIfAlias_Type()
)
atmAcctngIfAlias.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngIfAlias.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngIfAlias.setDescription("The 'alias' name for the interface as specified by a network manager, e.g., via a management set operation to modify the relevant instance of the ifAlias object. Note that in contrast to ifIndex, ifAlias provides a non-volatile 'handle' for the interface, the value of which is retained across agent reboots.")


class _AtmAcctngVpi_Type(Integer32):
    """Custom type atmAcctngVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_AtmAcctngVpi_Type.__name__ = "Integer32"
_AtmAcctngVpi_Object = MibScalar
atmAcctngVpi = _AtmAcctngVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 5),
    _AtmAcctngVpi_Type()
)
atmAcctngVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngVpi.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngVpi.setDescription("The VPI used for the connection.")


class _AtmAcctngVci_Type(Integer32):
    """Custom type atmAcctngVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_AtmAcctngVci_Type.__name__ = "Integer32"
_AtmAcctngVci_Object = MibScalar
atmAcctngVci = _AtmAcctngVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 6),
    _AtmAcctngVci_Type()
)
atmAcctngVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngVci.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngVci.setDescription("The VCI used for the connection.")
_AtmAcctngCallingParty_Type = AtmAddr
_AtmAcctngCallingParty_Object = MibScalar
atmAcctngCallingParty = _AtmAcctngCallingParty_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 7),
    _AtmAcctngCallingParty_Type()
)
atmAcctngCallingParty.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngCallingParty.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngCallingParty.setDescription("The connection's calling party. If unknown (e.g., for a PVC), then the value of this object is the zero-length string.")
_AtmAcctngCalledParty_Type = AtmAddr
_AtmAcctngCalledParty_Object = MibScalar
atmAcctngCalledParty = _AtmAcctngCalledParty_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 8),
    _AtmAcctngCalledParty_Type()
)
atmAcctngCalledParty.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngCalledParty.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngCalledParty.setDescription("The connection's called party. If unknown (e.g., for a PVC), then the value of this object is the zero-length string.")


class _AtmAcctngCallReference_Type(OctetString):
    """Custom type atmAcctngCallReference based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 3),
    )


_AtmAcctngCallReference_Type.__name__ = "OctetString"
_AtmAcctngCallReference_Object = MibScalar
atmAcctngCallReference = _AtmAcctngCallReference_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 9),
    _AtmAcctngCallReference_Type()
)
atmAcctngCallReference.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngCallReference.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngCallReference.setDescription("The connection's call reference value (e.g., from Q.2931). If unknown (e.g., for a PVC), then the value of this object is the zero-length string.")
_AtmAcctngStartTime_Type = DateAndTime
_AtmAcctngStartTime_Object = MibScalar
atmAcctngStartTime = _AtmAcctngStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 10),
    _AtmAcctngStartTime_Type()
)
atmAcctngStartTime.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngStartTime.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngStartTime.setDescription("The time when the connection was established.")
_AtmAcctngCollectionTime_Type = DateAndTime
_AtmAcctngCollectionTime_Object = MibScalar
atmAcctngCollectionTime = _AtmAcctngCollectionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 11),
    _AtmAcctngCollectionTime_Type()
)
atmAcctngCollectionTime.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngCollectionTime.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngCollectionTime.setDescription("The time at which the data in this record was collected.")


class _AtmAcctngCollectMode_Type(Integer32):
    """Custom type atmAcctngCollectMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("onRelease", 1),
          ("periodically", 2),
          ("onCommand", 3))
    )


_AtmAcctngCollectMode_Type.__name__ = "Integer32"
_AtmAcctngCollectMode_Object = MibScalar
atmAcctngCollectMode = _AtmAcctngCollectMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 12),
    _AtmAcctngCollectMode_Type()
)
atmAcctngCollectMode.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngCollectMode.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngCollectMode.setDescription("The reason why this connection data was collected.")
_AtmAcctngReleaseCause_Type = Integer32
_AtmAcctngReleaseCause_Object = MibScalar
atmAcctngReleaseCause = _AtmAcctngReleaseCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 13),
    _AtmAcctngReleaseCause_Type()
)
atmAcctngReleaseCause.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngReleaseCause.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngReleaseCause.setDescription("If the connection data was collected because of the release of an SVC, then this is the cause code in the Release message for the connection; otherwise, this object has the value zero.")


class _AtmAcctngServiceCategory_Type(Integer32):
    """Custom type atmAcctngServiceCategory based on Integer32"""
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
        *(("other", 1),
          ("cbr", 2),
          ("vbrRt", 3),
          ("vbrNrt", 4),
          ("abr", 5),
          ("ubr", 6),
          ("unknown", 7))
    )


_AtmAcctngServiceCategory_Type.__name__ = "Integer32"
_AtmAcctngServiceCategory_Object = MibScalar
atmAcctngServiceCategory = _AtmAcctngServiceCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 14),
    _AtmAcctngServiceCategory_Type()
)
atmAcctngServiceCategory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngServiceCategory.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngServiceCategory.setDescription("The connection's service category.")
_AtmAcctngTransmittedCells_Type = Counter64
_AtmAcctngTransmittedCells_Object = MibScalar
atmAcctngTransmittedCells = _AtmAcctngTransmittedCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 15),
    _AtmAcctngTransmittedCells_Type()
)
atmAcctngTransmittedCells.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngTransmittedCells.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngTransmittedCells.setDescription("The number of cells, including OAM cells, transmitted by this switch on this connection.")
_AtmAcctngTransmittedClp0Cells_Type = Counter64
_AtmAcctngTransmittedClp0Cells_Object = MibScalar
atmAcctngTransmittedClp0Cells = _AtmAcctngTransmittedClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 16),
    _AtmAcctngTransmittedClp0Cells_Type()
)
atmAcctngTransmittedClp0Cells.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngTransmittedClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngTransmittedClp0Cells.setDescription("The number of cells with CLP=0, including OAM cells, transmitted by this switch on this connection.")
_AtmAcctngReceivedCells_Type = Counter64
_AtmAcctngReceivedCells_Object = MibScalar
atmAcctngReceivedCells = _AtmAcctngReceivedCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 17),
    _AtmAcctngReceivedCells_Type()
)
atmAcctngReceivedCells.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngReceivedCells.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngReceivedCells.setDescription("The number of cells, including OAM cells, received by this switch on this connection.")
_AtmAcctngReceivedClp0Cells_Type = Counter64
_AtmAcctngReceivedClp0Cells_Object = MibScalar
atmAcctngReceivedClp0Cells = _AtmAcctngReceivedClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 18),
    _AtmAcctngReceivedClp0Cells_Type()
)
atmAcctngReceivedClp0Cells.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngReceivedClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngReceivedClp0Cells.setDescription("The number of cells with CLP=0, including OAM cells, received by this switch on this connection.")
_AtmAcctngTransmitTrafficDescriptorType_Type = ObjectIdentifier
_AtmAcctngTransmitTrafficDescriptorType_Object = MibScalar
atmAcctngTransmitTrafficDescriptorType = _AtmAcctngTransmitTrafficDescriptorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 19),
    _AtmAcctngTransmitTrafficDescriptorType_Type()
)
atmAcctngTransmitTrafficDescriptorType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorType.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorType.setReference("See atmTrafficDescriptorTypes in ATM-MIB.my in RFC 1695 and its successors.")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorType.setDescription("The traffic descriptor type (as defined in RFC 1695 and its successors) in the direction in which the switch transmits cells on the connection.")


class _AtmAcctngTransmitTrafficDescriptorParam1_Type(Integer32):
    """Custom type atmAcctngTransmitTrafficDescriptorParam1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmAcctngTransmitTrafficDescriptorParam1_Type.__name__ = "Integer32"
_AtmAcctngTransmitTrafficDescriptorParam1_Object = MibScalar
atmAcctngTransmitTrafficDescriptorParam1 = _AtmAcctngTransmitTrafficDescriptorParam1_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 20),
    _AtmAcctngTransmitTrafficDescriptorParam1_Type()
)
atmAcctngTransmitTrafficDescriptorParam1.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorParam1.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorParam1.setDescription("The first traffic descriptor parameter in the direction in which this switch transmits cells on this connection. Interpretation of this parameter is dependent on the value of atmAcctngTransmitTrafficDescriptorType.")


class _AtmAcctngTransmitTrafficDescriptorParam2_Type(Integer32):
    """Custom type atmAcctngTransmitTrafficDescriptorParam2 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmAcctngTransmitTrafficDescriptorParam2_Type.__name__ = "Integer32"
_AtmAcctngTransmitTrafficDescriptorParam2_Object = MibScalar
atmAcctngTransmitTrafficDescriptorParam2 = _AtmAcctngTransmitTrafficDescriptorParam2_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 21),
    _AtmAcctngTransmitTrafficDescriptorParam2_Type()
)
atmAcctngTransmitTrafficDescriptorParam2.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorParam2.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorParam2.setDescription("The second traffic descriptor parameter in the direction in which this switch transmits cells on this connection. Interpretation of this parameter is dependent on the value of atmAcctngTransmitTrafficDescriptorType.")


class _AtmAcctngTransmitTrafficDescriptorParam3_Type(Integer32):
    """Custom type atmAcctngTransmitTrafficDescriptorParam3 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmAcctngTransmitTrafficDescriptorParam3_Type.__name__ = "Integer32"
_AtmAcctngTransmitTrafficDescriptorParam3_Object = MibScalar
atmAcctngTransmitTrafficDescriptorParam3 = _AtmAcctngTransmitTrafficDescriptorParam3_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 22),
    _AtmAcctngTransmitTrafficDescriptorParam3_Type()
)
atmAcctngTransmitTrafficDescriptorParam3.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorParam3.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorParam3.setDescription("The third traffic descriptor parameter in the direction in which this switch transmits cells on this connection. Interpretation of this parameter is dependent on the value of atmAcctngTransmitTrafficDescriptorType.")


class _AtmAcctngTransmitTrafficDescriptorParam4_Type(Integer32):
    """Custom type atmAcctngTransmitTrafficDescriptorParam4 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmAcctngTransmitTrafficDescriptorParam4_Type.__name__ = "Integer32"
_AtmAcctngTransmitTrafficDescriptorParam4_Object = MibScalar
atmAcctngTransmitTrafficDescriptorParam4 = _AtmAcctngTransmitTrafficDescriptorParam4_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 23),
    _AtmAcctngTransmitTrafficDescriptorParam4_Type()
)
atmAcctngTransmitTrafficDescriptorParam4.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorParam4.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorParam4.setDescription("The fourth traffic descriptor parameter in the direction in which this switch transmits cells on this connection. Interpretation of this parameter is dependent on the value of atmAcctngTransmitTrafficDescriptorType.")


class _AtmAcctngTransmitTrafficDescriptorParam5_Type(Integer32):
    """Custom type atmAcctngTransmitTrafficDescriptorParam5 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmAcctngTransmitTrafficDescriptorParam5_Type.__name__ = "Integer32"
_AtmAcctngTransmitTrafficDescriptorParam5_Object = MibScalar
atmAcctngTransmitTrafficDescriptorParam5 = _AtmAcctngTransmitTrafficDescriptorParam5_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 24),
    _AtmAcctngTransmitTrafficDescriptorParam5_Type()
)
atmAcctngTransmitTrafficDescriptorParam5.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorParam5.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngTransmitTrafficDescriptorParam5.setDescription("The fifth traffic descriptor parameter in the direction in which this switch transmits cells on this connection. Interpretation of this parameter is dependent on the value of atmAcctngTransmitTrafficDescriptorType.")
_AtmAcctngReceiveTrafficDescriptorType_Type = ObjectIdentifier
_AtmAcctngReceiveTrafficDescriptorType_Object = MibScalar
atmAcctngReceiveTrafficDescriptorType = _AtmAcctngReceiveTrafficDescriptorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 25),
    _AtmAcctngReceiveTrafficDescriptorType_Type()
)
atmAcctngReceiveTrafficDescriptorType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorType.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorType.setReference("See atmTrafficDescriptorTypes in ATM-MIB.my in RFC 1695 and its successors.")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorType.setDescription("The traffic descriptor type (as defined in RFC 1695 and its successors) in the direction in which this switch receives cells on this connection.")


class _AtmAcctngReceiveTrafficDescriptorParam1_Type(Integer32):
    """Custom type atmAcctngReceiveTrafficDescriptorParam1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmAcctngReceiveTrafficDescriptorParam1_Type.__name__ = "Integer32"
_AtmAcctngReceiveTrafficDescriptorParam1_Object = MibScalar
atmAcctngReceiveTrafficDescriptorParam1 = _AtmAcctngReceiveTrafficDescriptorParam1_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 26),
    _AtmAcctngReceiveTrafficDescriptorParam1_Type()
)
atmAcctngReceiveTrafficDescriptorParam1.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorParam1.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorParam1.setDescription("The first traffic descriptor parameter in the direction in which this switch receives cells on this connection. Interpretation of this parameter is dependent on the value of atmAcctngReceiveTrafficDescriptorType.")


class _AtmAcctngReceiveTrafficDescriptorParam2_Type(Integer32):
    """Custom type atmAcctngReceiveTrafficDescriptorParam2 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmAcctngReceiveTrafficDescriptorParam2_Type.__name__ = "Integer32"
_AtmAcctngReceiveTrafficDescriptorParam2_Object = MibScalar
atmAcctngReceiveTrafficDescriptorParam2 = _AtmAcctngReceiveTrafficDescriptorParam2_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 27),
    _AtmAcctngReceiveTrafficDescriptorParam2_Type()
)
atmAcctngReceiveTrafficDescriptorParam2.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorParam2.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorParam2.setDescription("The second traffic descriptor parameter in the direction in which this switch receives cells on this connection. Interpretation of this parameter is dependent on the value of atmAcctngReceiveTrafficDescriptorType.")


class _AtmAcctngReceiveTrafficDescriptorParam3_Type(Integer32):
    """Custom type atmAcctngReceiveTrafficDescriptorParam3 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmAcctngReceiveTrafficDescriptorParam3_Type.__name__ = "Integer32"
_AtmAcctngReceiveTrafficDescriptorParam3_Object = MibScalar
atmAcctngReceiveTrafficDescriptorParam3 = _AtmAcctngReceiveTrafficDescriptorParam3_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 28),
    _AtmAcctngReceiveTrafficDescriptorParam3_Type()
)
atmAcctngReceiveTrafficDescriptorParam3.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorParam3.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorParam3.setDescription("The third traffic descriptor parameter in the direction in which this switch receives cells on this connection. Interpretation of this parameter is dependent on the value of atmAcctngReceiveTrafficDescriptorType.")


class _AtmAcctngReceiveTrafficDescriptorParam4_Type(Integer32):
    """Custom type atmAcctngReceiveTrafficDescriptorParam4 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmAcctngReceiveTrafficDescriptorParam4_Type.__name__ = "Integer32"
_AtmAcctngReceiveTrafficDescriptorParam4_Object = MibScalar
atmAcctngReceiveTrafficDescriptorParam4 = _AtmAcctngReceiveTrafficDescriptorParam4_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 29),
    _AtmAcctngReceiveTrafficDescriptorParam4_Type()
)
atmAcctngReceiveTrafficDescriptorParam4.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorParam4.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorParam4.setDescription("The fourth traffic descriptor parameter in the direction in which this switch receives cells on this connection. Interpretation of this parameter is dependent on the value of atmAcctngReceiveTrafficDescriptorType.")


class _AtmAcctngReceiveTrafficDescriptorParam5_Type(Integer32):
    """Custom type atmAcctngReceiveTrafficDescriptorParam5 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AtmAcctngReceiveTrafficDescriptorParam5_Type.__name__ = "Integer32"
_AtmAcctngReceiveTrafficDescriptorParam5_Object = MibScalar
atmAcctngReceiveTrafficDescriptorParam5 = _AtmAcctngReceiveTrafficDescriptorParam5_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 30),
    _AtmAcctngReceiveTrafficDescriptorParam5_Type()
)
atmAcctngReceiveTrafficDescriptorParam5.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorParam5.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngReceiveTrafficDescriptorParam5.setDescription("The fifth traffic descriptor parameter in the direction in which this switch receives cells on this connection. Interpretation of this parameter is dependent on the value of atmAcctngReceiveTrafficDescriptorType.")
_AtmAcctngCallingPartySubAddress_Type = AtmAddr
_AtmAcctngCallingPartySubAddress_Object = MibScalar
atmAcctngCallingPartySubAddress = _AtmAcctngCallingPartySubAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 31),
    _AtmAcctngCallingPartySubAddress_Type()
)
atmAcctngCallingPartySubAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngCallingPartySubAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngCallingPartySubAddress.setDescription("The connection's calling party sub-address. If the connection has no calling party sub-address, or it's value is unknown, then the value of this object is the zero-length string.")
_AtmAcctngCalledPartySubAddress_Type = AtmAddr
_AtmAcctngCalledPartySubAddress_Object = MibScalar
atmAcctngCalledPartySubAddress = _AtmAcctngCalledPartySubAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 32),
    _AtmAcctngCalledPartySubAddress_Type()
)
atmAcctngCalledPartySubAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngCalledPartySubAddress.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngCalledPartySubAddress.setDescription("The connection's called party sub-address. If the connection has no called party sub-address, or it's value is unknown, then the value of this object is the zero-length string.")


class _AtmAcctngRecordCrc16_Type(OctetString):
    """Custom type atmAcctngRecordCrc16 based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_AtmAcctngRecordCrc16_Type.__name__ = "OctetString"
_AtmAcctngRecordCrc16_Object = MibScalar
atmAcctngRecordCrc16 = _AtmAcctngRecordCrc16_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 33),
    _AtmAcctngRecordCrc16_Type()
)
atmAcctngRecordCrc16.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngRecordCrc16.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngRecordCrc16.setDescription("The value of the CRC-16 checksum (as defined by ISO 3309 (HDLC) and/or ITU X.25) calculated over the accounting record containing this object. While the mechanism for calculating/encoding the checksum value is specific to the method of encoding the accounting record, an accounting record containing this object is typically generated by initializing the value of this object to the all-zeros string ('0000'H), with the location of these zeros being saved. After generating the record, the checksum is calculated over the whole connection record and then the all-zeros value is overwritten (at the saved location) by the calculated value of the checksum.")
_AtmAcctngTransmittedPeakCells_Type = Integer32
_AtmAcctngTransmittedPeakCells_Object = MibScalar
atmAcctngTransmittedPeakCells = _AtmAcctngTransmittedPeakCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 34),
    _AtmAcctngTransmittedPeakCells_Type()
)
atmAcctngTransmittedPeakCells.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngTransmittedPeakCells.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngTransmittedPeakCells.setDescription("The number of cells transmitted on the connection within the peak 5-second sub-interval, where the peak sub-interval is the one having the highest value of any sub-interval in the current/completing accounting period. One accounting period ends and the next starts at the time of each 'periodic' collection of accounting information. A value of '-1' indicates that no peak value is available.")
_AtmAcctngReceivedPeakCells_Type = Integer32
_AtmAcctngReceivedPeakCells_Object = MibScalar
atmAcctngReceivedPeakCells = _AtmAcctngReceivedPeakCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 18, 1, 1, 35),
    _AtmAcctngReceivedPeakCells_Type()
)
atmAcctngReceivedPeakCells.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAcctngReceivedPeakCells.setStatus("current")
if mibBuilder.loadTexts:
    atmAcctngReceivedPeakCells.setDescription("The number of cells received on the connection within the peak 5-second sub-interval, where the peak sub-interval is the one having the highest value of any sub-interval in the current/completing accounting period. One accounting period ends and the next starts at the time of each 'periodic' collection of accounting information. A value of '-1' indicates that no peak value is available.")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ATM-ACCOUNTING-INFORMATION-MIB",
    **{"AtmAddr": AtmAddr,
       "atmAccountingInformationMIB": atmAccountingInformationMIB,
       "atmAcctngMIBObjects": atmAcctngMIBObjects,
       "atmAcctngDataObjects": atmAcctngDataObjects,
       "atmAcctngConnectionType": atmAcctngConnectionType,
       "atmAcctngCastType": atmAcctngCastType,
       "atmAcctngIfName": atmAcctngIfName,
       "atmAcctngIfAlias": atmAcctngIfAlias,
       "atmAcctngVpi": atmAcctngVpi,
       "atmAcctngVci": atmAcctngVci,
       "atmAcctngCallingParty": atmAcctngCallingParty,
       "atmAcctngCalledParty": atmAcctngCalledParty,
       "atmAcctngCallReference": atmAcctngCallReference,
       "atmAcctngStartTime": atmAcctngStartTime,
       "atmAcctngCollectionTime": atmAcctngCollectionTime,
       "atmAcctngCollectMode": atmAcctngCollectMode,
       "atmAcctngReleaseCause": atmAcctngReleaseCause,
       "atmAcctngServiceCategory": atmAcctngServiceCategory,
       "atmAcctngTransmittedCells": atmAcctngTransmittedCells,
       "atmAcctngTransmittedClp0Cells": atmAcctngTransmittedClp0Cells,
       "atmAcctngReceivedCells": atmAcctngReceivedCells,
       "atmAcctngReceivedClp0Cells": atmAcctngReceivedClp0Cells,
       "atmAcctngTransmitTrafficDescriptorType": atmAcctngTransmitTrafficDescriptorType,
       "atmAcctngTransmitTrafficDescriptorParam1": atmAcctngTransmitTrafficDescriptorParam1,
       "atmAcctngTransmitTrafficDescriptorParam2": atmAcctngTransmitTrafficDescriptorParam2,
       "atmAcctngTransmitTrafficDescriptorParam3": atmAcctngTransmitTrafficDescriptorParam3,
       "atmAcctngTransmitTrafficDescriptorParam4": atmAcctngTransmitTrafficDescriptorParam4,
       "atmAcctngTransmitTrafficDescriptorParam5": atmAcctngTransmitTrafficDescriptorParam5,
       "atmAcctngReceiveTrafficDescriptorType": atmAcctngReceiveTrafficDescriptorType,
       "atmAcctngReceiveTrafficDescriptorParam1": atmAcctngReceiveTrafficDescriptorParam1,
       "atmAcctngReceiveTrafficDescriptorParam2": atmAcctngReceiveTrafficDescriptorParam2,
       "atmAcctngReceiveTrafficDescriptorParam3": atmAcctngReceiveTrafficDescriptorParam3,
       "atmAcctngReceiveTrafficDescriptorParam4": atmAcctngReceiveTrafficDescriptorParam4,
       "atmAcctngReceiveTrafficDescriptorParam5": atmAcctngReceiveTrafficDescriptorParam5,
       "atmAcctngCallingPartySubAddress": atmAcctngCallingPartySubAddress,
       "atmAcctngCalledPartySubAddress": atmAcctngCalledPartySubAddress,
       "atmAcctngRecordCrc16": atmAcctngRecordCrc16,
       "atmAcctngTransmittedPeakCells": atmAcctngTransmittedPeakCells,
       "atmAcctngReceivedPeakCells": atmAcctngReceivedPeakCells}
)
