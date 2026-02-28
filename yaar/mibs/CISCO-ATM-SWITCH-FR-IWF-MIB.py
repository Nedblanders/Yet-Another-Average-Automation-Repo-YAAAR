# SNMP MIB module (CISCO-ATM-SWITCH-FR-IWF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-SWITCH-FR-IWF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:31 2026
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

(AtmTrafficDescrParamIndex,) = mibBuilder.importSymbols(
    "ATM-MIB",
    "AtmTrafficDescrParamIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(Unsigned32,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "Unsigned32")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoAtmSwitchFrIwfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 112)
)
if mibBuilder.loadTexts:
    ciscoAtmSwitchFrIwfMIB.setRevisions(
        ("2001-05-20 00:00",
         "2000-02-29 00:00",
         "1998-07-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmSwitchFrIwfMIB.setLastUpdated("200105200000Z")
if mibBuilder.loadTexts:
    ciscoAtmSwitchFrIwfMIB.setOrganization("Cisco Systems")
if mibBuilder.loadTexts:
    ciscoAtmSwitchFrIwfMIB.setContactInfo(" Cisco Systems, Inc. 170 West Tasman Drive, San Jose CA 95134-1706. Phone: +1 408 526 5260 Email: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmSwitchFrIwfMIB.setDescription("A MIB module for managing Frame Relay to ATM interworking connections, and Frame Relay to Frame Relay switched connections via an ATM switching fabric, on a Cisco ATM switch.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CasfTrafficDescrRow(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "Identifies an index into the casfTrafficDescrTable. The value 0 signifies that no row has been identified."


class DlciValue(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4194303),
    )

    if mibBuilder.loadTexts:
        description = "A numerical value identifying a Data Link Connection Identifier (DLCI) for a Frame Relay connection. The valid range of values depends on the format of the address field used, as described in ITU Recommendation Q.922. When a 2-octet address field is used, the value ranges from 0 to 1023."
    if mibBuilder.loadTexts:
        reference = "ITU Recommendation Q.922, ISDN Data Link Layer Specification For Frame Mode Bearer Services."


class ConnectionKind(TextualConvention, Integer32):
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
        *(("pvc", 1),
          ("svcIncoming", 2),
          ("svcOutgoing", 3),
          ("spvcInitiator", 4),
          ("spvcTarget", 5))
    )

    if mibBuilder.loadTexts:
        description = "The kind of connection, distinguished by the use of call control."


class AtmAddr(TextualConvention, OctetString):
    status = "current"
    displayHint = "1x"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 40),
    )

    if mibBuilder.loadTexts:
        description = "An ATM address. The semantics are implied by the length. The address types are: - no address (0 octets) - E.164 (8 octets) - NSAP (20 octets) In addition, when subaddresses are used the AtmAddr may represent the concatenation of address and subaddress. The associated address types are: - E.164, E.164 (16 octets) - E.164, NSAP (28 octets) - NSAP, NSAP (40 octets) Address lengths other than defined in this definition imply address types defined elsewhere. Note: The E.164 address is encoded in BCD format."


# MIB Managed Objects in the order of their OIDs

_CiscoAtmSwitchFrIwfMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmSwitchFrIwfMIBObjects = _CiscoAtmSwitchFrIwfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1)
)
_CasfFrTraffic_ObjectIdentity = ObjectIdentity
casfFrTraffic = _CasfFrTraffic_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1)
)
_CasfTrafficDescrTable_Object = MibTable
casfTrafficDescrTable = _CasfTrafficDescrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1, 1)
)
if mibBuilder.loadTexts:
    casfTrafficDescrTable.setStatus("current")
if mibBuilder.loadTexts:
    casfTrafficDescrTable.setDescription("This table contains a set of self-consistent Frame Relay traffic parameters. It is intended to be used to create Frame Relay to ATM interworking connections, hence a ATM traffic service category is also included. An entry in this table is associated with an equivalent entry in the ATM traffic descriptor table (atmTrafficDescrParamTable); the mapping is given by the object casfTrafficDescrAtmIndex. The agent will not permit deletion of the associated atmTrafficDescrEntry while the Frame Relay Traffic Descriptor entry exists. When creating an entry in this table, if the value of casfTrafficDescrAtmIndex is specified, the following cases are possible: (a) if no corresponding row exists in atmTrafficDescrParamTable, the agent will create such a row with the given index value. (b) if a corresponding row does exist in atmTrafficDescrParamTable, the agent compares the parameter values in casfTrafficDescrEntry and the corresponding atmTrafficDescrParamEntry. If the two entries are not equivalent, an error is returned, and row creation fails. When creating an entry in this table, if the value of casfTrafficDescrAtmIndex is not specified, the agent will assign a value to this object so that it refers to an equivalent entry in the atmTrafficDescrParamTable. If such an equivalent entry does not already exist, the agent will create one. The agent creates rows in this table for use with signaled connections. These are called 'transient' rows - they disappear when the connection is torn down, and are not saved in non-volatile memory. By convention, transient rows usually use high-numbered index values. Entries can be deleted by setting the row status to destroy(6). The agent denies the request if the row is in use by existing connections.")
_CasfTrafficDescrEntry_Object = MibTableRow
casfTrafficDescrEntry = _CasfTrafficDescrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1, 1, 1)
)
casfTrafficDescrEntry.setIndexNames(
    (0, "CISCO-ATM-SWITCH-FR-IWF-MIB", "casfTrafficDescrIndex"),
)
if mibBuilder.loadTexts:
    casfTrafficDescrEntry.setStatus("current")
if mibBuilder.loadTexts:
    casfTrafficDescrEntry.setDescription("Describes a traffic descriptor that is used by Frame Relay connections.")
_CasfTrafficDescrIndex_Type = CasfTrafficDescrRow
_CasfTrafficDescrIndex_Object = MibTableColumn
casfTrafficDescrIndex = _CasfTrafficDescrIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1, 1, 1, 1),
    _CasfTrafficDescrIndex_Type()
)
casfTrafficDescrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    casfTrafficDescrIndex.setStatus("current")
if mibBuilder.loadTexts:
    casfTrafficDescrIndex.setDescription("Uniquely identifies a row in this table.")
_CasfTrafficDescrCIR_Type = Unsigned32
_CasfTrafficDescrCIR_Object = MibTableColumn
casfTrafficDescrCIR = _CasfTrafficDescrCIR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1, 1, 1, 2),
    _CasfTrafficDescrCIR_Type()
)
casfTrafficDescrCIR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfTrafficDescrCIR.setStatus("current")
if mibBuilder.loadTexts:
    casfTrafficDescrCIR.setUnits("bits/sec")
if mibBuilder.loadTexts:
    casfTrafficDescrCIR.setDescription("The value of the Committed Information Rate (CIR) parameter.")
_CasfTrafficDescrBc_Type = Unsigned32
_CasfTrafficDescrBc_Object = MibTableColumn
casfTrafficDescrBc = _CasfTrafficDescrBc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1, 1, 1, 3),
    _CasfTrafficDescrBc_Type()
)
casfTrafficDescrBc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfTrafficDescrBc.setStatus("current")
if mibBuilder.loadTexts:
    casfTrafficDescrBc.setUnits("bits")
if mibBuilder.loadTexts:
    casfTrafficDescrBc.setDescription("The value of the Committed Burst Size (Bc) parameter.")
_CasfTrafficDescrBe_Type = Unsigned32
_CasfTrafficDescrBe_Object = MibTableColumn
casfTrafficDescrBe = _CasfTrafficDescrBe_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1, 1, 1, 4),
    _CasfTrafficDescrBe_Type()
)
casfTrafficDescrBe.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfTrafficDescrBe.setStatus("current")
if mibBuilder.loadTexts:
    casfTrafficDescrBe.setUnits("bits")
if mibBuilder.loadTexts:
    casfTrafficDescrBe.setDescription("The value of the Excess Burst Size (Be) parameter.")
_CasfTrafficDescrPIR_Type = Unsigned32
_CasfTrafficDescrPIR_Object = MibTableColumn
casfTrafficDescrPIR = _CasfTrafficDescrPIR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1, 1, 1, 5),
    _CasfTrafficDescrPIR_Type()
)
casfTrafficDescrPIR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfTrafficDescrPIR.setStatus("current")
if mibBuilder.loadTexts:
    casfTrafficDescrPIR.setUnits("bits/sec")
if mibBuilder.loadTexts:
    casfTrafficDescrPIR.setDescription("The value of the Peak Information Rate (PIR) parameter.")


class _CasfTrafficDescrServCategory_Type(Integer32):
    """Custom type casfTrafficDescrServCategory based on Integer32"""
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
        *(("vbrNrt", 1),
          ("abr", 2),
          ("ubr", 3),
          ("vbrRt", 4))
    )


_CasfTrafficDescrServCategory_Type.__name__ = "Integer32"
_CasfTrafficDescrServCategory_Object = MibTableColumn
casfTrafficDescrServCategory = _CasfTrafficDescrServCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1, 1, 1, 6),
    _CasfTrafficDescrServCategory_Type()
)
casfTrafficDescrServCategory.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfTrafficDescrServCategory.setStatus("current")
if mibBuilder.loadTexts:
    casfTrafficDescrServCategory.setReference("ATM Forum Traffic Management Specification, Version 4.0, af-tm-0056.000, June 1996.")
if mibBuilder.loadTexts:
    casfTrafficDescrServCategory.setDescription("The service category, as defined for ATM.")
_CasfTrafficDescrAtmIndex_Type = AtmTrafficDescrParamIndex
_CasfTrafficDescrAtmIndex_Object = MibTableColumn
casfTrafficDescrAtmIndex = _CasfTrafficDescrAtmIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1, 1, 1, 7),
    _CasfTrafficDescrAtmIndex_Type()
)
casfTrafficDescrAtmIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfTrafficDescrAtmIndex.setStatus("current")
if mibBuilder.loadTexts:
    casfTrafficDescrAtmIndex.setDescription("The index of the equivalent entry in the atmTrafficDescrParamTable.")
_CasfTrafficDescrRowStatus_Type = RowStatus
_CasfTrafficDescrRowStatus_Object = MibTableColumn
casfTrafficDescrRowStatus = _CasfTrafficDescrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 1, 1, 1, 8),
    _CasfTrafficDescrRowStatus_Type()
)
casfTrafficDescrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfTrafficDescrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    casfTrafficDescrRowStatus.setDescription("Used to create, delete and modify this row. None of the columnar values (other than this one) can be modified while the row is active.")
_CasfFrVC_ObjectIdentity = ObjectIdentity
casfFrVC = _CasfFrVC_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2)
)
_CasfVcEndptTable_Object = MibTable
casfVcEndptTable = _CasfVcEndptTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1)
)
if mibBuilder.loadTexts:
    casfVcEndptTable.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptTable.setDescription("This table contains information about Frame Relay end-points of FR-ATM interworking connections on the switch. When an entry is created in this table, the agent creates a corresponding entry in the atmVclTable of ATM-MIB, to represent the configuration on the internal ATM port. The mapping between an entry in this table, and the corresponding entry in the atmVclTable is shown in the casfFAMapTable and the casfAFMapTable. Entries can be created or deleted in this table by an NMS using the casfVcEndptRowStatus object. To create a PVC connection end-point, the value of casfVcEndptConnKind must be 'pvc'. To create a soft VC initiator end-point, set the value of casfVcEndptConnKind to 'spvcInitiator', and specify the value of casfVcEndptSpvcRemoteAddr and casfVcEndptSpvcRemoteType. If the value of casfVcEndptSpvcRemoteType is 'frameRelay', you must also specify the value of casfVcEndptSpvcRemoteDlci. Activating the conceptual row will then cause the agent to attempt to establish a connection to the remote frame relay interface. If the value of casfVcEndptSpvcRemoteType is 'atm', you must specify the values of casfVcEndptSpvcRemoteVpi and casfVcEndptSpvcRemoteVci. Activating the conceptual row will then cause the agent to attempt to establish a connection to the remote ATM interface. The agent creates an entry in this table when an incoming signaling request causes a soft VC connection to be established with a local frame relay interface as the destination. The value of casfVcEndptConnKind in this case will be 'spvcTarget'. Such entries cannot be modified or deleted by network management. They will be deleted when the connection is removed by signaling.")
_CasfVcEndptEntry_Object = MibTableRow
casfVcEndptEntry = _CasfVcEndptEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1)
)
casfVcEndptEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptDlci"),
)
if mibBuilder.loadTexts:
    casfVcEndptEntry.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptEntry.setDescription("Models a bidirectional Frame Relay VC end-point. The ifIndex identifies an ifTable entry for a Frame Relay interface on this device.")
_CasfVcEndptDlci_Type = DlciValue
_CasfVcEndptDlci_Object = MibTableColumn
casfVcEndptDlci = _CasfVcEndptDlci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 1),
    _CasfVcEndptDlci_Type()
)
casfVcEndptDlci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    casfVcEndptDlci.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptDlci.setDescription("The value of the Data Link Connection Identifier (DLCI) which identifies this connection end-point.")
_CasfVcEndptRxTrafficDescrRow_Type = CasfTrafficDescrRow
_CasfVcEndptRxTrafficDescrRow_Object = MibTableColumn
casfVcEndptRxTrafficDescrRow = _CasfVcEndptRxTrafficDescrRow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 2),
    _CasfVcEndptRxTrafficDescrRow_Type()
)
casfVcEndptRxTrafficDescrRow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptRxTrafficDescrRow.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptRxTrafficDescrRow.setDescription("Identifies the entry in the casfTrafficDescrTable which applies to the receive direction at this connection end-point. For connections that negotiate traffic parameters through signaling (e.g. ABR connections), this object points to the desired traffic parameters, while the object casfVcEndptRxNegTrafficDescrRow points to the negotiated traffic parameters, for the receive direction.")
_CasfVcEndptTxTrafficDescrRow_Type = CasfTrafficDescrRow
_CasfVcEndptTxTrafficDescrRow_Object = MibTableColumn
casfVcEndptTxTrafficDescrRow = _CasfVcEndptTxTrafficDescrRow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 3),
    _CasfVcEndptTxTrafficDescrRow_Type()
)
casfVcEndptTxTrafficDescrRow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptTxTrafficDescrRow.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptTxTrafficDescrRow.setDescription("Identifies the entry in the casfTrafficDescrTable which applies to the transmit direction at this connection end-point. For connections that negotiate traffic parameters through signaling (e.g. ABR connections), this object points to the desired traffic parameters, while the object casfVcEndptTxNegTrafficDescrRow points to the negotiated traffic parameter, for the transmit direction.")
_CasfVcEndptRxNegTrafficDescrRow_Type = CasfTrafficDescrRow
_CasfVcEndptRxNegTrafficDescrRow_Object = MibTableColumn
casfVcEndptRxNegTrafficDescrRow = _CasfVcEndptRxNegTrafficDescrRow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 4),
    _CasfVcEndptRxNegTrafficDescrRow_Type()
)
casfVcEndptRxNegTrafficDescrRow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcEndptRxNegTrafficDescrRow.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptRxNegTrafficDescrRow.setDescription("Identifies the entry in the casfTrafficDescrTable which contains negotiated traffic parameters applied to the receive direction of this connection end-point. This object is not instantiated if this is not the calling side of a soft VC, or if there is no traffic negotiation.")
_CasfVcEndptTxNegTrafficDescrRow_Type = CasfTrafficDescrRow
_CasfVcEndptTxNegTrafficDescrRow_Object = MibTableColumn
casfVcEndptTxNegTrafficDescrRow = _CasfVcEndptTxNegTrafficDescrRow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 5),
    _CasfVcEndptTxNegTrafficDescrRow_Type()
)
casfVcEndptTxNegTrafficDescrRow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcEndptTxNegTrafficDescrRow.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptTxNegTrafficDescrRow.setDescription("Identifies the entry in the casfTrafficDescrTable which contains negotiated traffic parameters applied to the transmit direction of this connection endpoint. This object is not instantiated if this is not the calling side of a soft VC, or if there is no traffic negotiation.")


class _CasfVcEndptConnKind_Type(ConnectionKind):
    """Custom type casfVcEndptConnKind based on ConnectionKind"""
    defaultValue = 1


_CasfVcEndptConnKind_Type.__name__ = "ConnectionKind"
_CasfVcEndptConnKind_Object = MibTableColumn
casfVcEndptConnKind = _CasfVcEndptConnKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 6),
    _CasfVcEndptConnKind_Type()
)
casfVcEndptConnKind.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptConnKind.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptConnKind.setDescription("The connection kind. The value can be set prior to the row becoming 'active'. To create a pvc connection endpoint, set this value to pvc(1). To create a soft VC connection endpoint, set this value to spvcInitiator(4), and specify the value of casfVcEndptSpvcRemoteAddr. The values svcIncoming(2), svcOutgoing(3), and spvcTarget(5) can not be written.")


class _CasfVcEndptIwfType_Type(Integer32):
    """Custom type casfVcEndptIwfType based on Integer32"""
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
        *(("network", 1),
          ("serviceTransparent", 2),
          ("serviceTranslation", 3),
          ("rfc1973", 4))
    )


_CasfVcEndptIwfType_Type.__name__ = "Integer32"
_CasfVcEndptIwfType_Object = MibTableColumn
casfVcEndptIwfType = _CasfVcEndptIwfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 7),
    _CasfVcEndptIwfType_Type()
)
casfVcEndptIwfType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptIwfType.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptIwfType.setDescription("The type of the interworking function. The value can be set prior to the row becoming 'active'.")


class _CasfVcEndptClpMode_Type(Integer32):
    """Custom type casfVcEndptClpMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("clpIfDe", 1),
          ("clpIsZero", 2),
          ("clpIsOne", 3))
    )


_CasfVcEndptClpMode_Type.__name__ = "Integer32"
_CasfVcEndptClpMode_Object = MibTableColumn
casfVcEndptClpMode = _CasfVcEndptClpMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 8),
    _CasfVcEndptClpMode_Type()
)
casfVcEndptClpMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptClpMode.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptClpMode.setDescription("Specifies how to map from Discard Eligibility (DE) bit on the Frame Relay side to Congestion Loss Priority (CLP) bit on the ATM side. For network interworking, clpIfDe(1) corresponds to Mode 1 as defined in FRF.5, section 4.4.1. clpIsZero(2) and clpIsOne(3) correspond to Mode 2 as defined in FRF.5, section 4.4.1. For service interworking, clpIfDe(1) corresponds to Mode 1 as defined in FRF.8, section 4.2.1. clpIsZero(2) and clpIsOne(3) correspond to Mode 2 as defined in FRF.8, section 4.2.1.")


class _CasfVcEndptDeMode_Type(Integer32):
    """Custom type casfVcEndptDeMode based on Integer32"""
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
        *(("deIfClpOrFrsscsDe", 1),
          ("deIfFrsscsDe", 2),
          ("deIfClp", 3),
          ("deIsZero", 4),
          ("deIsOne", 5))
    )


_CasfVcEndptDeMode_Type.__name__ = "Integer32"
_CasfVcEndptDeMode_Object = MibTableColumn
casfVcEndptDeMode = _CasfVcEndptDeMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 9),
    _CasfVcEndptDeMode_Type()
)
casfVcEndptDeMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptDeMode.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptDeMode.setDescription("Specifies how to map from Congestion Loss Priority (CLP) bit on the ATM side to Discard Eligibility (DE) bit on the Frame Relay side. See the Frame Relay Forum specifications FRF.5 and FRF.8 for definitions of Mode 1 and Mode 2. For network interworking, the valid values are: deIfClpOrFrsscsDe(1) -- Mode 1 of FRF.5 section 4.4.2 deIfFrsscsDe(2) -- Mode 2 of FRF.5 section 4.4.2 For service interworking, the valid values are: deIfClp(3) -- Mode 1 of FRF.8 section 4.2.2 deIsZero(4) and deIsOne(5) -- Mode 2 of FRF.8 section 4.2.2 ")


class _CasfVcEndptEfciMode_Type(Integer32):
    """Custom type casfVcEndptEfciMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("efciIfFecn", 1),
          ("efciIsZero", 2))
    )


_CasfVcEndptEfciMode_Type.__name__ = "Integer32"
_CasfVcEndptEfciMode_Object = MibTableColumn
casfVcEndptEfciMode = _CasfVcEndptEfciMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 10),
    _CasfVcEndptEfciMode_Type()
)
casfVcEndptEfciMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptEfciMode.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptEfciMode.setDescription("Specifies how to map from FECN field in the Frame Relay PDU to the EFCI field in ATM cells, in case of service interworking. This object does not apply to network interworking. efciIfFecn(1) and efciIsZero(2) correspond to Mode 1 and Mode 2 (as defined in FRF.8, section 4.3.1.1), respectively.")


class _CasfVcEndptUpcMode_Type(Integer32):
    """Custom type casfVcEndptUpcMode based on Integer32"""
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
        *(("pass", 1),
          ("tagDrop", 2),
          ("tag", 3),
          ("drop", 4))
    )


_CasfVcEndptUpcMode_Type.__name__ = "Integer32"
_CasfVcEndptUpcMode_Object = MibTableColumn
casfVcEndptUpcMode = _CasfVcEndptUpcMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 11),
    _CasfVcEndptUpcMode_Type()
)
casfVcEndptUpcMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptUpcMode.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptUpcMode.setDescription("Specifies the action taken by Usage Parameter Control (UPC) at the ingress port.")
_CasfVcEndptSpvcRemoteAddr_Type = AtmAddr
_CasfVcEndptSpvcRemoteAddr_Object = MibTableColumn
casfVcEndptSpvcRemoteAddr = _CasfVcEndptSpvcRemoteAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 12),
    _CasfVcEndptSpvcRemoteAddr_Type()
)
casfVcEndptSpvcRemoteAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptSpvcRemoteAddr.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptSpvcRemoteAddr.setDescription("The ATM address of the remote end of the soft VC. The value can be set prior to the row becoming 'active', and if the value of casfVcEndptConnKind is spvcInitiator(4). The agent will return an inconsistentValue error on sets if the value of casfVcEndptConnKind is other than spvcInitiator(4). If the value of casfVcEndptConnKind spvcTarget(5), this object is initialized by the agent. This object is instantiated only if the value of casfVcEndptConnKind is spvcInitiator(4) or spvcTarget(5).")


class _CasfVcEndptSpvcRemoteType_Type(Integer32):
    """Custom type casfVcEndptSpvcRemoteType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("frameRelay", 2),
          ("atm", 3))
    )


_CasfVcEndptSpvcRemoteType_Type.__name__ = "Integer32"
_CasfVcEndptSpvcRemoteType_Object = MibTableColumn
casfVcEndptSpvcRemoteType = _CasfVcEndptSpvcRemoteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 13),
    _CasfVcEndptSpvcRemoteType_Type()
)
casfVcEndptSpvcRemoteType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptSpvcRemoteType.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptSpvcRemoteType.setDescription("The type of the remote end of the soft VC. This object is instantiated only if the value of casfVcEndptConnKind is spvcInitiator(4) or spvcTarget(5). The agent will return an inconsistentValue error on sets if the value of casfVcEndptConnKind is other than spvcInitiator(4) or spvcTarget(5).")
_CasfVcEndptSpvcRemoteDlci_Type = DlciValue
_CasfVcEndptSpvcRemoteDlci_Object = MibTableColumn
casfVcEndptSpvcRemoteDlci = _CasfVcEndptSpvcRemoteDlci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 14),
    _CasfVcEndptSpvcRemoteDlci_Type()
)
casfVcEndptSpvcRemoteDlci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptSpvcRemoteDlci.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptSpvcRemoteDlci.setDescription("The DLCI value to be used at the remote end of the soft VC. The value can be set prior to the row becoming 'active', and if the value of casfVcEndptConnKind is spvcInitiator(4), and the value of casfVcEndptSpvcRemoteType is frameRelay(2). The object is instantiated only if the value of casfVcEndptSpvcRemoteType is frameRelay(2). The agent will return an inconsistentValue error on sets if the value of casfVcEndptSpvcRemoteType is other than frameRelay(2).")


class _CasfVcEndptSpvcRemoteVpi_Type(Integer32):
    """Custom type casfVcEndptSpvcRemoteVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CasfVcEndptSpvcRemoteVpi_Type.__name__ = "Integer32"
_CasfVcEndptSpvcRemoteVpi_Object = MibTableColumn
casfVcEndptSpvcRemoteVpi = _CasfVcEndptSpvcRemoteVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 15),
    _CasfVcEndptSpvcRemoteVpi_Type()
)
casfVcEndptSpvcRemoteVpi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptSpvcRemoteVpi.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptSpvcRemoteVpi.setDescription("The VPI value to be used at the remote end of the soft VC. The value can be set prior to the row becoming 'active', and if the value of casfVcEndptConnKind is spvcInitiator(4), and the value of casfVcEndptSpvcRemoteType is atm(3). The object is instantiated only if the value of casfVcEndptSpvcRemoteType is atm(3). The agent will return an inconsistentValue error on sets if the value of casfVcEndptSpvcRemoteType is other than atm(3).")


class _CasfVcEndptSpvcRemoteVci_Type(Integer32):
    """Custom type casfVcEndptSpvcRemoteVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CasfVcEndptSpvcRemoteVci_Type.__name__ = "Integer32"
_CasfVcEndptSpvcRemoteVci_Object = MibTableColumn
casfVcEndptSpvcRemoteVci = _CasfVcEndptSpvcRemoteVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 16),
    _CasfVcEndptSpvcRemoteVci_Type()
)
casfVcEndptSpvcRemoteVci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptSpvcRemoteVci.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptSpvcRemoteVci.setDescription("The VCI value to be used at the remote end of the soft VC. The value can be set prior to the row becoming 'active', and if the value of casfVcEndptConnKind is spvcInitiator(4), and the value of casfVcEndptSpvcRemoteType is atm(3). The object is instantiated only if the value of casfVcEndptSpvcRemoteType is atm(3). The agent will return an inconsistentValue error on sets if the value of casfVcEndptSpvcRemoteType is other than atm(3).")
_CasfVcEndptCreationTime_Type = TimeStamp
_CasfVcEndptCreationTime_Object = MibTableColumn
casfVcEndptCreationTime = _CasfVcEndptCreationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 17),
    _CasfVcEndptCreationTime_Type()
)
casfVcEndptCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcEndptCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptCreationTime.setDescription("The time when this row was created.")


class _CasfVcEndptRcvdSigStatus_Type(Integer32):
    """Custom type casfVcEndptRcvdSigStatus based on Integer32"""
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
        *(("deleted", 1),
          ("active", 2),
          ("inactive", 3),
          ("none", 4))
    )


_CasfVcEndptRcvdSigStatus_Type.__name__ = "Integer32"
_CasfVcEndptRcvdSigStatus_Object = MibTableColumn
casfVcEndptRcvdSigStatus = _CasfVcEndptRcvdSigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 18),
    _CasfVcEndptRcvdSigStatus_Type()
)
casfVcEndptRcvdSigStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcEndptRcvdSigStatus.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptRcvdSigStatus.setReference(" Q.933 Annex A. This object is a copy of frPVCEndptRcvdSigStatus from RFC1604.")
if mibBuilder.loadTexts:
    casfVcEndptRcvdSigStatus.setDescription("The value of this object identifies the PVC status received via the local in-channel signaling procedures for this PVC end-point. This object is only pertinent for interfaces that perform the bidirectional procedures. For user-to-network network side procedures, the value of this object should be none(4).")
_CasfVcEndptRowStatus_Type = RowStatus
_CasfVcEndptRowStatus_Object = MibTableColumn
casfVcEndptRowStatus = _CasfVcEndptRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 19),
    _CasfVcEndptRowStatus_Type()
)
casfVcEndptRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcEndptRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    casfVcEndptRowStatus.setDescription("Used to create, modify or delete this row.")


class _CasfVcSignalStandardCalledIe_Type(TruthValue):
    """Custom type casfVcSignalStandardCalledIe based on TruthValue"""
    defaultValue = 2


_CasfVcSignalStandardCalledIe_Type.__name__ = "TruthValue"
_CasfVcSignalStandardCalledIe_Object = MibTableColumn
casfVcSignalStandardCalledIe = _CasfVcSignalStandardCalledIe_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 2, 1, 1, 20),
    _CasfVcSignalStandardCalledIe_Type()
)
casfVcSignalStandardCalledIe.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    casfVcSignalStandardCalledIe.setStatus("current")
if mibBuilder.loadTexts:
    casfVcSignalStandardCalledIe.setReference(" ATM Forum specification AF-CS-0127.000 for standard encoding of Soft PVC IE.")
if mibBuilder.loadTexts:
    casfVcSignalStandardCalledIe.setDescription("Specifies whether or not to signal the standard (from the ATM-Forum PNNI Soft PVC Addendum) format of the Called Soft PVC IE, as opposed to the proprietary encoding we have used for the network-interworking case to a frame-relay destination.")
_CasfFrInterface_ObjectIdentity = ObjectIdentity
casfFrInterface = _CasfFrInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3)
)
_CasfFrLmiTable_Object = MibTable
casfFrLmiTable = _CasfFrLmiTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1)
)
if mibBuilder.loadTexts:
    casfFrLmiTable.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiTable.setDescription("This table contains frame relay Local Management Interface (LMI) parameters and counters. There is one entry for each frame relay interface. Entries come and go in this table as frame relay interfaces are created and deleted in the device.")
_CasfFrLmiEntry_Object = MibTableRow
casfFrLmiEntry = _CasfFrLmiEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1)
)
casfFrLmiEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    casfFrLmiEntry.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiEntry.setDescription("Frame relay LMI objects for a particular frame relay interface, which is identified by the ifIndex value in the INDEX clause.")


class _CasfFrLmiProtocol_Type(Integer32):
    """Custom type casfFrLmiProtocol based on Integer32"""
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
        *(("none", 1),
          ("lmi", 2),
          ("ansiT1617D", 3),
          ("ansiT1617B", 4),
          ("ccittQ933A", 5))
    )


_CasfFrLmiProtocol_Type.__name__ = "Integer32"
_CasfFrLmiProtocol_Object = MibTableColumn
casfFrLmiProtocol = _CasfFrLmiProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 1),
    _CasfFrLmiProtocol_Type()
)
casfFrLmiProtocol.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfFrLmiProtocol.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiProtocol.setDescription("Identifies the Local In-Channel Signaling Protocol that is used for this frame relay port.")


class _CasfFrLmiType_Type(Integer32):
    """Custom type casfFrLmiType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("dte", 1),
          ("dce", 2),
          ("nni", 3))
    )


_CasfFrLmiType_Type.__name__ = "Integer32"
_CasfFrLmiType_Object = MibTableColumn
casfFrLmiType = _CasfFrLmiType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 2),
    _CasfFrLmiType_Type()
)
casfFrLmiType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfFrLmiType.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiType.setDescription("Identifies the Local In-Channel Signaling Procedure that is used for this frame relay port. A dte performs only user-side procedures. A dce performs only network-side procedures. An nni performs bidirectional procedures.")


class _CasfFrLmiUserN391_Type(Integer32):
    """Custom type casfFrLmiUserN391 based on Integer32"""
    defaultValue = 6

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CasfFrLmiUserN391_Type.__name__ = "Integer32"
_CasfFrLmiUserN391_Object = MibTableColumn
casfFrLmiUserN391 = _CasfFrLmiUserN391_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 3),
    _CasfFrLmiUserN391_Type()
)
casfFrLmiUserN391.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfFrLmiUserN391.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiUserN391.setReference("Draft American National Standard T1.617-1991, Section D.7 Counter N391.")
if mibBuilder.loadTexts:
    casfFrLmiUserN391.setDescription("Number of status enquiry intervals that pass before issuance of a full status enquiry mes- sage.")


class _CasfFrLmiUserN392_Type(Integer32):
    """Custom type casfFrLmiUserN392 based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CasfFrLmiUserN392_Type.__name__ = "Integer32"
_CasfFrLmiUserN392_Object = MibTableColumn
casfFrLmiUserN392 = _CasfFrLmiUserN392_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 4),
    _CasfFrLmiUserN392_Type()
)
casfFrLmiUserN392.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfFrLmiUserN392.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiUserN392.setReference("Draft American National Standard T1.617-1991, Section D.5.1 Counter N392.")
if mibBuilder.loadTexts:
    casfFrLmiUserN392.setDescription("The maximum number of unanswered Status Enquiries the device shall accept before declaring the interface down.")


class _CasfFrLmiUserN393_Type(Integer32):
    """Custom type casfFrLmiUserN393 based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CasfFrLmiUserN393_Type.__name__ = "Integer32"
_CasfFrLmiUserN393_Object = MibTableColumn
casfFrLmiUserN393 = _CasfFrLmiUserN393_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 5),
    _CasfFrLmiUserN393_Type()
)
casfFrLmiUserN393.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfFrLmiUserN393.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiUserN393.setReference("Draft American National Standard T1.617-1991, Section D.5.2 Counter N393.")
if mibBuilder.loadTexts:
    casfFrLmiUserN393.setDescription("The number of status polling intervals over which the error threshold is counted. For example, if within N393 number of events the device receives N392 number of errors, the interface is marked as down.")


class _CasfFrLmiUserT391_Type(Integer32):
    """Custom type casfFrLmiUserT391 based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 30),
    )


_CasfFrLmiUserT391_Type.__name__ = "Integer32"
_CasfFrLmiUserT391_Object = MibTableColumn
casfFrLmiUserT391 = _CasfFrLmiUserT391_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 6),
    _CasfFrLmiUserT391_Type()
)
casfFrLmiUserT391.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfFrLmiUserT391.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiUserT391.setUnits("seconds")
if mibBuilder.loadTexts:
    casfFrLmiUserT391.setReference("Draft American National Standard T1.617-1991, Section D.7 Timer T391.")
if mibBuilder.loadTexts:
    casfFrLmiUserT391.setDescription("The number of seconds between successive status enquiry messages.")


class _CasfFrLmiNetN392_Type(Integer32):
    """Custom type casfFrLmiNetN392 based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CasfFrLmiNetN392_Type.__name__ = "Integer32"
_CasfFrLmiNetN392_Object = MibTableColumn
casfFrLmiNetN392 = _CasfFrLmiNetN392_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 7),
    _CasfFrLmiNetN392_Type()
)
casfFrLmiNetN392.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfFrLmiNetN392.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiNetN392.setReference("Draft American National Standard T1.617-1991, Section D.7 Timer N392.")
if mibBuilder.loadTexts:
    casfFrLmiNetN392.setDescription("The value of the network-side error threshold for this frame relay port.")


class _CasfFrLmiNetN393_Type(Integer32):
    """Custom type casfFrLmiNetN393 based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CasfFrLmiNetN393_Type.__name__ = "Integer32"
_CasfFrLmiNetN393_Object = MibTableColumn
casfFrLmiNetN393 = _CasfFrLmiNetN393_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 8),
    _CasfFrLmiNetN393_Type()
)
casfFrLmiNetN393.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfFrLmiNetN393.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiNetN393.setReference("Draft American National Standard T1.617-1991, Section D.7 Timer N393.")
if mibBuilder.loadTexts:
    casfFrLmiNetN393.setDescription("The value of the network-side monitored events count for this frame relay port. If, within N393 number of events, the network-side receives N392 number of errors, the interface is marked as down.")


class _CasfFrLmiNetT392_Type(Integer32):
    """Custom type casfFrLmiNetT392 based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 30),
    )


_CasfFrLmiNetT392_Type.__name__ = "Integer32"
_CasfFrLmiNetT392_Object = MibTableColumn
casfFrLmiNetT392 = _CasfFrLmiNetT392_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 9),
    _CasfFrLmiNetT392_Type()
)
casfFrLmiNetT392.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfFrLmiNetT392.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiNetT392.setUnits("seconds")
if mibBuilder.loadTexts:
    casfFrLmiNetT392.setReference("Draft American National Standard T1.617-1991, Section D.7 Timer T392.")
if mibBuilder.loadTexts:
    casfFrLmiNetT392.setDescription("The value of the network-side polling verification timer for this frame relay port.")
_CasfFrLmiEnquiryIns_Type = Counter32
_CasfFrLmiEnquiryIns_Object = MibTableColumn
casfFrLmiEnquiryIns = _CasfFrLmiEnquiryIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 10),
    _CasfFrLmiEnquiryIns_Type()
)
casfFrLmiEnquiryIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfFrLmiEnquiryIns.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiEnquiryIns.setUnits("messages")
if mibBuilder.loadTexts:
    casfFrLmiEnquiryIns.setDescription("Number of Status Enquiry messages received.")
_CasfFrLmiEnquiryOuts_Type = Counter32
_CasfFrLmiEnquiryOuts_Object = MibTableColumn
casfFrLmiEnquiryOuts = _CasfFrLmiEnquiryOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 11),
    _CasfFrLmiEnquiryOuts_Type()
)
casfFrLmiEnquiryOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfFrLmiEnquiryOuts.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiEnquiryOuts.setUnits("messages")
if mibBuilder.loadTexts:
    casfFrLmiEnquiryOuts.setDescription("Number of Status Enquiry messages sent.")
_CasfFrLmiStatusIns_Type = Counter32
_CasfFrLmiStatusIns_Object = MibTableColumn
casfFrLmiStatusIns = _CasfFrLmiStatusIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 12),
    _CasfFrLmiStatusIns_Type()
)
casfFrLmiStatusIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfFrLmiStatusIns.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiStatusIns.setUnits("messages")
if mibBuilder.loadTexts:
    casfFrLmiStatusIns.setDescription("Number of Status messages received.")
_CasfFrLmiStatusOuts_Type = Counter32
_CasfFrLmiStatusOuts_Object = MibTableColumn
casfFrLmiStatusOuts = _CasfFrLmiStatusOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 13),
    _CasfFrLmiStatusOuts_Type()
)
casfFrLmiStatusOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfFrLmiStatusOuts.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiStatusOuts.setUnits("messages")
if mibBuilder.loadTexts:
    casfFrLmiStatusOuts.setDescription("Number of Status messages sent.")
_CasfFrLmiStatusTimeouts_Type = Counter32
_CasfFrLmiStatusTimeouts_Object = MibTableColumn
casfFrLmiStatusTimeouts = _CasfFrLmiStatusTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 14),
    _CasfFrLmiStatusTimeouts_Type()
)
casfFrLmiStatusTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfFrLmiStatusTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiStatusTimeouts.setDescription("Number of times when timeout occurred on waiting for Status message")
_CasfFrLmiStatusEnqTimeouts_Type = Counter32
_CasfFrLmiStatusEnqTimeouts_Object = MibTableColumn
casfFrLmiStatusEnqTimeouts = _CasfFrLmiStatusEnqTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 1, 1, 15),
    _CasfFrLmiStatusEnqTimeouts_Type()
)
casfFrLmiStatusEnqTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfFrLmiStatusEnqTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    casfFrLmiStatusEnqTimeouts.setDescription("Number of times when timeout occurred on waiting for Status Enquiry message")
_CasfConfIfTable_Object = MibTable
casfConfIfTable = _CasfConfIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 2)
)
if mibBuilder.loadTexts:
    casfConfIfTable.setStatus("current")
if mibBuilder.loadTexts:
    casfConfIfTable.setDescription("Contains an entry for each Frame Relay interface that supports FR-ATM interworking connections. An entry contains interworking related parameters for the interface.")
_CasfConfIfEntry_Object = MibTableRow
casfConfIfEntry = _CasfConfIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 2, 1)
)
casfConfIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    casfConfIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    casfConfIfEntry.setDescription("Configuration parameters for interworking at a Frame Relay interface.")
_CasfConfIfAtmAddress_Type = AtmAddr
_CasfConfIfAtmAddress_Object = MibTableColumn
casfConfIfAtmAddress = _CasfConfIfAtmAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 2, 1, 1),
    _CasfConfIfAtmAddress_Type()
)
casfConfIfAtmAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfConfIfAtmAddress.setStatus("current")
if mibBuilder.loadTexts:
    casfConfIfAtmAddress.setDescription("The ATM Address that identifies this interface. This address can be used to setup soft VC's to this interface over an ATM network.")


class _CasfConfIfUpcIntent_Type(Integer32):
    """Custom type casfConfIfUpcIntent based on Integer32"""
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
        *(("pass", 1),
          ("tagDrop", 2),
          ("tag", 3),
          ("drop", 4))
    )


_CasfConfIfUpcIntent_Type.__name__ = "Integer32"
_CasfConfIfUpcIntent_Object = MibTableColumn
casfConfIfUpcIntent = _CasfConfIfUpcIntent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 2, 1, 2),
    _CasfConfIfUpcIntent_Type()
)
casfConfIfUpcIntent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfConfIfUpcIntent.setStatus("current")
if mibBuilder.loadTexts:
    casfConfIfUpcIntent.setDescription("Specifies the default Usage Parameter Control (UPC) action to use at this interface for connections that do not explicitly specify a UPC action.")


class _CasfConfIfBcDefault_Type(Integer32):
    """Custom type casfConfIfBcDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32768),
    )


_CasfConfIfBcDefault_Type.__name__ = "Integer32"
_CasfConfIfBcDefault_Object = MibTableColumn
casfConfIfBcDefault = _CasfConfIfBcDefault_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 2, 1, 3),
    _CasfConfIfBcDefault_Type()
)
casfConfIfBcDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfConfIfBcDefault.setStatus("current")
if mibBuilder.loadTexts:
    casfConfIfBcDefault.setUnits("bits")
if mibBuilder.loadTexts:
    casfConfIfBcDefault.setDescription("Specifies the default Committed Burst Size (Bc) value to use at this interface for connections that do not explicitly specify the value of Bc.")


class _CasfConfIfCledSpvcDeModeDef_Type(Integer32):
    """Custom type casfConfIfCledSpvcDeModeDef based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("deIfClpOrFrsscsDe", 1),
          ("deIfFrsscsDe", 2))
    )


_CasfConfIfCledSpvcDeModeDef_Type.__name__ = "Integer32"
_CasfConfIfCledSpvcDeModeDef_Object = MibTableColumn
casfConfIfCledSpvcDeModeDef = _CasfConfIfCledSpvcDeModeDef_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 2, 1, 4),
    _CasfConfIfCledSpvcDeModeDef_Type()
)
casfConfIfCledSpvcDeModeDef.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfConfIfCledSpvcDeModeDef.setStatus("current")
if mibBuilder.loadTexts:
    casfConfIfCledSpvcDeModeDef.setReference(" ATM Forum specification AF-CS-0127.000 for standard encoding of Soft PVC IE.")
if mibBuilder.loadTexts:
    casfConfIfCledSpvcDeModeDef.setDescription("Specifies the default mapping from Congestion Loss Priority (CLP) bit on the ATM side to Discard Eligibility (DE) bit on the Frame Relay side. This is used when receiving a soft PVC Setup using the standard encoding of the called Soft PVC IE. Otherwise a proprietary encoding provides this information.")


class _CasfConfIfCledSpvcClpModeDef_Type(Integer32):
    """Custom type casfConfIfCledSpvcClpModeDef based on Integer32"""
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
        *(("clpIfDe", 1),
          ("clpIfIsZero", 2),
          ("clpIfIsOne", 3))
    )


_CasfConfIfCledSpvcClpModeDef_Type.__name__ = "Integer32"
_CasfConfIfCledSpvcClpModeDef_Object = MibTableColumn
casfConfIfCledSpvcClpModeDef = _CasfConfIfCledSpvcClpModeDef_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 3, 2, 1, 5),
    _CasfConfIfCledSpvcClpModeDef_Type()
)
casfConfIfCledSpvcClpModeDef.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casfConfIfCledSpvcClpModeDef.setStatus("current")
if mibBuilder.loadTexts:
    casfConfIfCledSpvcClpModeDef.setReference(" ATM Forum specification AF-CS-0127.000 for standard encoding of Soft PVC IE.")
if mibBuilder.loadTexts:
    casfConfIfCledSpvcClpModeDef.setDescription("Specifies the default mapping from Discard Eligibility (DE) bit on the Frame Relay side to Congestion Loss Priority (CLP) bit on the ATM side.This is used when receiving a soft PVC Setup using the standard encoding of the called Soft PVC IE. Otherwise a proprietary encoding provides this information.")
_CasfFrCounts_ObjectIdentity = ObjectIdentity
casfFrCounts = _CasfFrCounts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4)
)
_CasfVcCountTable_Object = MibTable
casfVcCountTable = _CasfVcCountTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1)
)
if mibBuilder.loadTexts:
    casfVcCountTable.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountTable.setDescription("A table containing counters at Frame Relay connection end-points. Entries in this table are created and deleted whenever corresponding entries in the casfVcEndptTable are created and deleted.")
_CasfVcCountEntry_Object = MibTableRow
casfVcCountEntry = _CasfVcCountEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1)
)
casfVcCountEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptDlci"),
)
if mibBuilder.loadTexts:
    casfVcCountEntry.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountEntry.setDescription("Counters at a Frame Relay connection end-point, which is identified by the ifIndex of the Frame Relay interface and the DLCI number.")
_CasfVcCountReceivedFrames_Type = Counter32
_CasfVcCountReceivedFrames_Object = MibTableColumn
casfVcCountReceivedFrames = _CasfVcCountReceivedFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 1),
    _CasfVcCountReceivedFrames_Type()
)
casfVcCountReceivedFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountReceivedFrames.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountReceivedFrames.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountReceivedFrames.setDescription("Number of frames received.")
_CasfVcCountReceivedOctets_Type = Counter32
_CasfVcCountReceivedOctets_Object = MibTableColumn
casfVcCountReceivedOctets = _CasfVcCountReceivedOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 2),
    _CasfVcCountReceivedOctets_Type()
)
casfVcCountReceivedOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountReceivedOctets.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountReceivedOctets.setUnits("octets")
if mibBuilder.loadTexts:
    casfVcCountReceivedOctets.setDescription("Number of octets received. This counter counts octets from the beginning of the frame relay header field to the end of user data.")
_CasfVcCountReceivedFECNs_Type = Counter32
_CasfVcCountReceivedFECNs_Object = MibTableColumn
casfVcCountReceivedFECNs = _CasfVcCountReceivedFECNs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 3),
    _CasfVcCountReceivedFECNs_Type()
)
casfVcCountReceivedFECNs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountReceivedFECNs.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountReceivedFECNs.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountReceivedFECNs.setDescription("Number of frames received from the network with the FECN (Forward Explicit Congestion Notification) bit set.")
_CasfVcCountReceivedBECNs_Type = Counter32
_CasfVcCountReceivedBECNs_Object = MibTableColumn
casfVcCountReceivedBECNs = _CasfVcCountReceivedBECNs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 4),
    _CasfVcCountReceivedBECNs_Type()
)
casfVcCountReceivedBECNs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountReceivedBECNs.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountReceivedBECNs.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountReceivedBECNs.setDescription("Number of frames received from the network with the BECN (Backward Explicit Network Congestion) bit set.")
_CasfVcCountReceivedDEs_Type = Counter32
_CasfVcCountReceivedDEs_Object = MibTableColumn
casfVcCountReceivedDEs = _CasfVcCountReceivedDEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 5),
    _CasfVcCountReceivedDEs_Type()
)
casfVcCountReceivedDEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountReceivedDEs.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountReceivedDEs.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountReceivedDEs.setDescription("Number of frames received with the Discard Eligibility (DE) bit set.")
_CasfVcCountInDiscards_Type = Counter32
_CasfVcCountInDiscards_Object = MibTableColumn
casfVcCountInDiscards = _CasfVcCountInDiscards_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 6),
    _CasfVcCountInDiscards_Type()
)
casfVcCountInDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountInDiscards.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountInDiscards.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountInDiscards.setDescription("Number of frames received that were discarded at ingress. Possible reasons are policing, congestion.")
_CasfVcCountOutDiscards_Type = Counter32
_CasfVcCountOutDiscards_Object = MibTableColumn
casfVcCountOutDiscards = _CasfVcCountOutDiscards_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 7),
    _CasfVcCountOutDiscards_Type()
)
casfVcCountOutDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountOutDiscards.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountOutDiscards.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountOutDiscards.setDescription("Number of frames that were to be transmitted but were discarded. Possible reasons are policing, lack of buffers.")
_CasfVcCountSentFrames_Type = Counter32
_CasfVcCountSentFrames_Object = MibTableColumn
casfVcCountSentFrames = _CasfVcCountSentFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 8),
    _CasfVcCountSentFrames_Type()
)
casfVcCountSentFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountSentFrames.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountSentFrames.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountSentFrames.setDescription("Number of frames sent.")
_CasfVcCountSentOctets_Type = Counter32
_CasfVcCountSentOctets_Object = MibTableColumn
casfVcCountSentOctets = _CasfVcCountSentOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 9),
    _CasfVcCountSentOctets_Type()
)
casfVcCountSentOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountSentOctets.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountSentOctets.setUnits("octets")
if mibBuilder.loadTexts:
    casfVcCountSentOctets.setDescription("Number of octets sent. This counter counts octets from the beginning of the frame relay header field to the end of user data.")
_CasfVcCountSentFECNs_Type = Counter32
_CasfVcCountSentFECNs_Object = MibTableColumn
casfVcCountSentFECNs = _CasfVcCountSentFECNs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 10),
    _CasfVcCountSentFECNs_Type()
)
casfVcCountSentFECNs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountSentFECNs.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountSentFECNs.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountSentFECNs.setDescription("Number of frames that were sent with the FECN bit set.")
_CasfVcCountSentBECNs_Type = Counter32
_CasfVcCountSentBECNs_Object = MibTableColumn
casfVcCountSentBECNs = _CasfVcCountSentBECNs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 11),
    _CasfVcCountSentBECNs_Type()
)
casfVcCountSentBECNs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountSentBECNs.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountSentBECNs.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountSentBECNs.setDescription("Number of frames sent with the BECN bit set.")
_CasfVcCountSentDEs_Type = Counter32
_CasfVcCountSentDEs_Object = MibTableColumn
casfVcCountSentDEs = _CasfVcCountSentDEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 12),
    _CasfVcCountSentDEs_Type()
)
casfVcCountSentDEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountSentDEs.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountSentDEs.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountSentDEs.setDescription("Number of frames sent with the DE bit set.")
_CasfVcCountTaggedFECNs_Type = Counter32
_CasfVcCountTaggedFECNs_Object = MibTableColumn
casfVcCountTaggedFECNs = _CasfVcCountTaggedFECNs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 13),
    _CasfVcCountTaggedFECNs_Type()
)
casfVcCountTaggedFECNs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountTaggedFECNs.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountTaggedFECNs.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountTaggedFECNs.setDescription("Number of frames for which the switch set the FECN bit.")
_CasfVcCountTaggedBECNs_Type = Counter32
_CasfVcCountTaggedBECNs_Object = MibTableColumn
casfVcCountTaggedBECNs = _CasfVcCountTaggedBECNs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 14),
    _CasfVcCountTaggedBECNs_Type()
)
casfVcCountTaggedBECNs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountTaggedBECNs.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountTaggedBECNs.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountTaggedBECNs.setDescription("Number of frames for which the switch set the BECN bit.")
_CasfVcCountTaggedDEs_Type = Counter32
_CasfVcCountTaggedDEs_Object = MibTableColumn
casfVcCountTaggedDEs = _CasfVcCountTaggedDEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 1, 1, 15),
    _CasfVcCountTaggedDEs_Type()
)
casfVcCountTaggedDEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcCountTaggedDEs.setStatus("current")
if mibBuilder.loadTexts:
    casfVcCountTaggedDEs.setUnits("frames")
if mibBuilder.loadTexts:
    casfVcCountTaggedDEs.setDescription("Number of frames for which the switch set the DE bit.")
_CasfVcIwfCountTable_Object = MibTable
casfVcIwfCountTable = _CasfVcIwfCountTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 2)
)
if mibBuilder.loadTexts:
    casfVcIwfCountTable.setStatus("current")
if mibBuilder.loadTexts:
    casfVcIwfCountTable.setDescription("This table contains counters at the Frame Relay endpoint of FR-ATM interworking connections. There is an entry in this table corresponding to each entry in casfVcEndptTable.")
_CasfVcIwfCountEntry_Object = MibTableRow
casfVcIwfCountEntry = _CasfVcIwfCountEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 2, 1)
)
casfVcIwfCountEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptDlci"),
)
if mibBuilder.loadTexts:
    casfVcIwfCountEntry.setStatus("current")
if mibBuilder.loadTexts:
    casfVcIwfCountEntry.setDescription("A set of counters at the Frame Relay endpoint of a FR-ATM interworking connection.")
_CasfVcIwfCountInUnknownProts_Type = Counter32
_CasfVcIwfCountInUnknownProts_Object = MibTableColumn
casfVcIwfCountInUnknownProts = _CasfVcIwfCountInUnknownProts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 2, 1, 1),
    _CasfVcIwfCountInUnknownProts_Type()
)
casfVcIwfCountInUnknownProts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcIwfCountInUnknownProts.setStatus("current")
if mibBuilder.loadTexts:
    casfVcIwfCountInUnknownProts.setDescription("Frames received with unknown protocol. This event is counted only for connections with service interworking in translation mode. For other types of connections, this count will remain at zero.")
_CasfVcIwfCountOutUnknownProts_Type = Counter32
_CasfVcIwfCountOutUnknownProts_Object = MibTableColumn
casfVcIwfCountOutUnknownProts = _CasfVcIwfCountOutUnknownProts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 2, 1, 2),
    _CasfVcIwfCountOutUnknownProts_Type()
)
casfVcIwfCountOutUnknownProts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcIwfCountOutUnknownProts.setStatus("current")
if mibBuilder.loadTexts:
    casfVcIwfCountOutUnknownProts.setDescription("Outbound frames that were not transmitted because they contained an unknown protocol. This event is counted only for connections with service interworking in translation mode. For other types of connections, this count will remain at zero.")
_CasfVcIwfCountReassemblyTimeouts_Type = Counter32
_CasfVcIwfCountReassemblyTimeouts_Object = MibTableColumn
casfVcIwfCountReassemblyTimeouts = _CasfVcIwfCountReassemblyTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 2, 1, 3),
    _CasfVcIwfCountReassemblyTimeouts_Type()
)
casfVcIwfCountReassemblyTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcIwfCountReassemblyTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    casfVcIwfCountReassemblyTimeouts.setDescription("The number of frames which could not be completely reassembled due to a reassembly timeout, and were thus discarded before being transmitted on this connection.")
_CasfVcIwfCountLengthErrors_Type = Counter32
_CasfVcIwfCountLengthErrors_Object = MibTableColumn
casfVcIwfCountLengthErrors = _CasfVcIwfCountLengthErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 2, 1, 4),
    _CasfVcIwfCountLengthErrors_Type()
)
casfVcIwfCountLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcIwfCountLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    casfVcIwfCountLengthErrors.setDescription("The number of reassembled frames intended to be transmitted on this connection for which the AAL5 PDU trailer length fields did not match the actual PDU length, and were thus discarded.")
_CasfVcIwfCountCrcErrors_Type = Counter32
_CasfVcIwfCountCrcErrors_Object = MibTableColumn
casfVcIwfCountCrcErrors = _CasfVcIwfCountCrcErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 2, 1, 5),
    _CasfVcIwfCountCrcErrors_Type()
)
casfVcIwfCountCrcErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcIwfCountCrcErrors.setStatus("current")
if mibBuilder.loadTexts:
    casfVcIwfCountCrcErrors.setDescription("The number of reassembled frames intended to be transmitted on this connection for which the AAL5 PDU had CRC errors, and were thus discarded.")
_CasfVcIwfCountTotalDiscardFrames_Type = Counter32
_CasfVcIwfCountTotalDiscardFrames_Object = MibTableColumn
casfVcIwfCountTotalDiscardFrames = _CasfVcIwfCountTotalDiscardFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 4, 2, 1, 6),
    _CasfVcIwfCountTotalDiscardFrames_Type()
)
casfVcIwfCountTotalDiscardFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfVcIwfCountTotalDiscardFrames.setStatus("current")
if mibBuilder.loadTexts:
    casfVcIwfCountTotalDiscardFrames.setDescription("The number of frames intended to be transmitted on this connection that were discarded due to any reason including those described in other objects in this table (e.g., frames that were discarded because insufficient buffer space was available for reassembling the frame).")
_CasfMapping_ObjectIdentity = ObjectIdentity
casfMapping = _CasfMapping_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5)
)
_CasfFAMapTable_Object = MibTable
casfFAMapTable = _CasfFAMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 1)
)
if mibBuilder.loadTexts:
    casfFAMapTable.setStatus("current")
if mibBuilder.loadTexts:
    casfFAMapTable.setDescription("This table provides mapping from a DLCI on a Frame Relay interface to a VPI/VCI on an internal ATM interface.")
_CasfFAMapEntry_Object = MibTableRow
casfFAMapEntry = _CasfFAMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 1, 1)
)
casfFAMapEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFAMapDlci"),
)
if mibBuilder.loadTexts:
    casfFAMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    casfFAMapEntry.setDescription("Given the ifIndex of a frame relay interface, and a DLCI on that interface, this entry provides the ifIndex and VPI/VCI on the corresponding internal atm interface.")
_CasfFAMapDlci_Type = DlciValue
_CasfFAMapDlci_Object = MibTableColumn
casfFAMapDlci = _CasfFAMapDlci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 1, 1, 1),
    _CasfFAMapDlci_Type()
)
casfFAMapDlci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    casfFAMapDlci.setStatus("current")
if mibBuilder.loadTexts:
    casfFAMapDlci.setDescription("The DLCI value.")
_CasfFAMapInternalAtmInterface_Type = InterfaceIndex
_CasfFAMapInternalAtmInterface_Object = MibTableColumn
casfFAMapInternalAtmInterface = _CasfFAMapInternalAtmInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 1, 1, 2),
    _CasfFAMapInternalAtmInterface_Type()
)
casfFAMapInternalAtmInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfFAMapInternalAtmInterface.setStatus("current")
if mibBuilder.loadTexts:
    casfFAMapInternalAtmInterface.setDescription("The ifIndex of the internal ATM interface to which this DLCI is mapped.")


class _CasfFAMapInternalAtmVpi_Type(Integer32):
    """Custom type casfFAMapInternalAtmVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CasfFAMapInternalAtmVpi_Type.__name__ = "Integer32"
_CasfFAMapInternalAtmVpi_Object = MibTableColumn
casfFAMapInternalAtmVpi = _CasfFAMapInternalAtmVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 1, 1, 3),
    _CasfFAMapInternalAtmVpi_Type()
)
casfFAMapInternalAtmVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfFAMapInternalAtmVpi.setStatus("current")
if mibBuilder.loadTexts:
    casfFAMapInternalAtmVpi.setDescription("The VPI value to which this DLCI is mapped.")


class _CasfFAMapInternalAtmVci_Type(Integer32):
    """Custom type casfFAMapInternalAtmVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CasfFAMapInternalAtmVci_Type.__name__ = "Integer32"
_CasfFAMapInternalAtmVci_Object = MibTableColumn
casfFAMapInternalAtmVci = _CasfFAMapInternalAtmVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 1, 1, 4),
    _CasfFAMapInternalAtmVci_Type()
)
casfFAMapInternalAtmVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfFAMapInternalAtmVci.setStatus("current")
if mibBuilder.loadTexts:
    casfFAMapInternalAtmVci.setDescription("The VCI value to which this DLCI is mapped.")
_CasfAFMapTable_Object = MibTable
casfAFMapTable = _CasfAFMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 2)
)
if mibBuilder.loadTexts:
    casfAFMapTable.setStatus("current")
if mibBuilder.loadTexts:
    casfAFMapTable.setDescription("This table provides mapping from an atmVclEntry on an internal ATM internal to a casfVcEndptEntry on a Frame Relay interface.")
_CasfAFMapEntry_Object = MibTableRow
casfAFMapEntry = _CasfAFMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 2, 1)
)
casfAFMapEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-SWITCH-FR-IWF-MIB", "casfAFMapAtmVpi"),
    (0, "CISCO-ATM-SWITCH-FR-IWF-MIB", "casfAFMapAtmVci"),
)
if mibBuilder.loadTexts:
    casfAFMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    casfAFMapEntry.setDescription("Given the ifIndex of an internal ATM interface, and VPI/VCI, provides the ifIndex of a Frame Relay interface and DLCI, if such mapping exists. The value of ifType for an internal ATM interface is propVirtual(53). For every such interface on the switch, this table contains an entry for each virtual channel link (VCL) that maps to a frame relay connection. Entries in this table come and go as the corresponding frame relay connections come and go.")


class _CasfAFMapAtmVpi_Type(Integer32):
    """Custom type casfAFMapAtmVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CasfAFMapAtmVpi_Type.__name__ = "Integer32"
_CasfAFMapAtmVpi_Object = MibTableColumn
casfAFMapAtmVpi = _CasfAFMapAtmVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 2, 1, 1),
    _CasfAFMapAtmVpi_Type()
)
casfAFMapAtmVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    casfAFMapAtmVpi.setStatus("current")
if mibBuilder.loadTexts:
    casfAFMapAtmVpi.setDescription("The VPI value of the Virtual Channel Link (VCL) on the ATM interface.")


class _CasfAFMapAtmVci_Type(Integer32):
    """Custom type casfAFMapAtmVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CasfAFMapAtmVci_Type.__name__ = "Integer32"
_CasfAFMapAtmVci_Object = MibTableColumn
casfAFMapAtmVci = _CasfAFMapAtmVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 2, 1, 2),
    _CasfAFMapAtmVci_Type()
)
casfAFMapAtmVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    casfAFMapAtmVci.setStatus("current")
if mibBuilder.loadTexts:
    casfAFMapAtmVci.setDescription("The VCI value of the Virtual Channel Link (VCL) on the ATM interface.")
_CasfAFMapFrIndex_Type = InterfaceIndex
_CasfAFMapFrIndex_Object = MibTableColumn
casfAFMapFrIndex = _CasfAFMapFrIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 2, 1, 3),
    _CasfAFMapFrIndex_Type()
)
casfAFMapFrIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfAFMapFrIndex.setStatus("current")
if mibBuilder.loadTexts:
    casfAFMapFrIndex.setDescription("The ifIndex of the frame relay interface that this VCL maps to.")
_CasfAFMapFrDlci_Type = DlciValue
_CasfAFMapFrDlci_Object = MibTableColumn
casfAFMapFrDlci = _CasfAFMapFrDlci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 1, 5, 2, 1, 4),
    _CasfAFMapFrDlci_Type()
)
casfAFMapFrDlci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casfAFMapFrDlci.setStatus("current")
if mibBuilder.loadTexts:
    casfAFMapFrDlci.setDescription("The DLCI on the frame relay interface that this VCL maps to.")
_CiscoAtmSFrIwfMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAtmSFrIwfMIBConformance = _CiscoAtmSFrIwfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 3)
)
_CiscoAtmSFrIwfMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmSFrIwfMIBCompliances = _CiscoAtmSFrIwfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 3, 1)
)
_CiscoAtmSFrIwfMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmSFrIwfMIBGroups = _CiscoAtmSFrIwfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 3, 2)
)

# Managed Objects groups

ciscoAtmSFrIwfConfConnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 3, 2, 1)
)
ciscoAtmSFrIwfConfConnGroup.setObjects(
      *(("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfTrafficDescrCIR"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfTrafficDescrBc"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfTrafficDescrBe"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfTrafficDescrPIR"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfTrafficDescrServCategory"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfTrafficDescrAtmIndex"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfTrafficDescrRowStatus"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptRxTrafficDescrRow"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptTxTrafficDescrRow"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptRxNegTrafficDescrRow"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptTxNegTrafficDescrRow"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptConnKind"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptIwfType"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptClpMode"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptDeMode"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptEfciMode"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptUpcMode"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptCreationTime"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptRcvdSigStatus"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptSpvcRemoteAddr"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptSpvcRemoteType"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptSpvcRemoteDlci"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptSpvcRemoteVpi"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptSpvcRemoteVci"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcEndptRowStatus"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcSignalStandardCalledIe"))
)
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfConfConnGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfConfConnGroup.setDescription("A collection of objects which allow configuration of FR-ATM connections on an ATM switch.")

ciscoAtmSFrIwfLmiGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 3, 2, 2)
)
ciscoAtmSFrIwfLmiGroup.setObjects(
      *(("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiProtocol"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiType"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiUserN391"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiUserN392"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiUserN393"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiUserT391"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiNetN392"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiNetN393"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiNetT392"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiEnquiryIns"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiEnquiryOuts"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiStatusIns"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiStatusOuts"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiStatusTimeouts"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFrLmiStatusEnqTimeouts"))
)
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfLmiGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfLmiGroup.setDescription("A collection of objects for configuring and monitoring LMI on an FR interface.")

ciscoAtmSFrIwfConfIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 3, 2, 3)
)
ciscoAtmSFrIwfConfIfGroup.setObjects(
      *(("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfConfIfAtmAddress"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfConfIfUpcIntent"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfConfIfBcDefault"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfConfIfCledSpvcDeModeDef"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfConfIfCledSpvcClpModeDef"))
)
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfConfIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfConfIfGroup.setDescription("A collection of objects which allow configuration of interworking related parameters on an FR interface.")

ciscoAtmSFrIwfVcStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 3, 2, 4)
)
ciscoAtmSFrIwfVcStatsGroup.setObjects(
      *(("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountReceivedFrames"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountReceivedOctets"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountReceivedFECNs"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountReceivedBECNs"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountReceivedDEs"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountInDiscards"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountOutDiscards"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountSentFrames"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountSentOctets"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountSentFECNs"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountSentBECNs"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountSentDEs"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountTaggedFECNs"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountTaggedBECNs"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcCountTaggedDEs"))
)
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfVcStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfVcStatsGroup.setDescription("A collection of counters at FR VC end-points.")

ciscoAtmSFrIwfVcIwStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 3, 2, 5)
)
ciscoAtmSFrIwfVcIwStatsGroup.setObjects(
      *(("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcIwfCountInUnknownProts"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcIwfCountOutUnknownProts"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcIwfCountReassemblyTimeouts"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcIwfCountLengthErrors"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcIwfCountCrcErrors"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfVcIwfCountTotalDiscardFrames"))
)
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfVcIwStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfVcIwStatsGroup.setDescription("A collection of counters related to FR-ATM interworking at FR VC end-points.")

ciscoAtmSFrIwfMappingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 3, 2, 6)
)
ciscoAtmSFrIwfMappingGroup.setObjects(
      *(("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFAMapInternalAtmInterface"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFAMapInternalAtmVpi"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfFAMapInternalAtmVci"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfAFMapFrIndex"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "casfAFMapFrDlci"))
)
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfMappingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfMappingGroup.setDescription("A collection of objects that describe the mapping from a FR connection end-point to an ATM VCL, and vice versa.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAtmSFrIwfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 112, 3, 1, 1)
)
ciscoAtmSFrIwfMIBCompliance.setObjects(
      *(("CISCO-ATM-SWITCH-FR-IWF-MIB", "ciscoAtmSFrIwfConfConnGroup"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "ciscoAtmSFrIwfLmiGroup"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "ciscoAtmSFrIwfConfIfGroup"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "ciscoAtmSFrIwfVcStatsGroup"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "ciscoAtmSFrIwfVcIwStatsGroup"),
        ("CISCO-ATM-SWITCH-FR-IWF-MIB", "ciscoAtmSFrIwfMappingGroup"))
)
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmSFrIwfMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Atm Switch FR IWF MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-SWITCH-FR-IWF-MIB",
    **{"CasfTrafficDescrRow": CasfTrafficDescrRow,
       "DlciValue": DlciValue,
       "ConnectionKind": ConnectionKind,
       "AtmAddr": AtmAddr,
       "ciscoAtmSwitchFrIwfMIB": ciscoAtmSwitchFrIwfMIB,
       "ciscoAtmSwitchFrIwfMIBObjects": ciscoAtmSwitchFrIwfMIBObjects,
       "casfFrTraffic": casfFrTraffic,
       "casfTrafficDescrTable": casfTrafficDescrTable,
       "casfTrafficDescrEntry": casfTrafficDescrEntry,
       "casfTrafficDescrIndex": casfTrafficDescrIndex,
       "casfTrafficDescrCIR": casfTrafficDescrCIR,
       "casfTrafficDescrBc": casfTrafficDescrBc,
       "casfTrafficDescrBe": casfTrafficDescrBe,
       "casfTrafficDescrPIR": casfTrafficDescrPIR,
       "casfTrafficDescrServCategory": casfTrafficDescrServCategory,
       "casfTrafficDescrAtmIndex": casfTrafficDescrAtmIndex,
       "casfTrafficDescrRowStatus": casfTrafficDescrRowStatus,
       "casfFrVC": casfFrVC,
       "casfVcEndptTable": casfVcEndptTable,
       "casfVcEndptEntry": casfVcEndptEntry,
       "casfVcEndptDlci": casfVcEndptDlci,
       "casfVcEndptRxTrafficDescrRow": casfVcEndptRxTrafficDescrRow,
       "casfVcEndptTxTrafficDescrRow": casfVcEndptTxTrafficDescrRow,
       "casfVcEndptRxNegTrafficDescrRow": casfVcEndptRxNegTrafficDescrRow,
       "casfVcEndptTxNegTrafficDescrRow": casfVcEndptTxNegTrafficDescrRow,
       "casfVcEndptConnKind": casfVcEndptConnKind,
       "casfVcEndptIwfType": casfVcEndptIwfType,
       "casfVcEndptClpMode": casfVcEndptClpMode,
       "casfVcEndptDeMode": casfVcEndptDeMode,
       "casfVcEndptEfciMode": casfVcEndptEfciMode,
       "casfVcEndptUpcMode": casfVcEndptUpcMode,
       "casfVcEndptSpvcRemoteAddr": casfVcEndptSpvcRemoteAddr,
       "casfVcEndptSpvcRemoteType": casfVcEndptSpvcRemoteType,
       "casfVcEndptSpvcRemoteDlci": casfVcEndptSpvcRemoteDlci,
       "casfVcEndptSpvcRemoteVpi": casfVcEndptSpvcRemoteVpi,
       "casfVcEndptSpvcRemoteVci": casfVcEndptSpvcRemoteVci,
       "casfVcEndptCreationTime": casfVcEndptCreationTime,
       "casfVcEndptRcvdSigStatus": casfVcEndptRcvdSigStatus,
       "casfVcEndptRowStatus": casfVcEndptRowStatus,
       "casfVcSignalStandardCalledIe": casfVcSignalStandardCalledIe,
       "casfFrInterface": casfFrInterface,
       "casfFrLmiTable": casfFrLmiTable,
       "casfFrLmiEntry": casfFrLmiEntry,
       "casfFrLmiProtocol": casfFrLmiProtocol,
       "casfFrLmiType": casfFrLmiType,
       "casfFrLmiUserN391": casfFrLmiUserN391,
       "casfFrLmiUserN392": casfFrLmiUserN392,
       "casfFrLmiUserN393": casfFrLmiUserN393,
       "casfFrLmiUserT391": casfFrLmiUserT391,
       "casfFrLmiNetN392": casfFrLmiNetN392,
       "casfFrLmiNetN393": casfFrLmiNetN393,
       "casfFrLmiNetT392": casfFrLmiNetT392,
       "casfFrLmiEnquiryIns": casfFrLmiEnquiryIns,
       "casfFrLmiEnquiryOuts": casfFrLmiEnquiryOuts,
       "casfFrLmiStatusIns": casfFrLmiStatusIns,
       "casfFrLmiStatusOuts": casfFrLmiStatusOuts,
       "casfFrLmiStatusTimeouts": casfFrLmiStatusTimeouts,
       "casfFrLmiStatusEnqTimeouts": casfFrLmiStatusEnqTimeouts,
       "casfConfIfTable": casfConfIfTable,
       "casfConfIfEntry": casfConfIfEntry,
       "casfConfIfAtmAddress": casfConfIfAtmAddress,
       "casfConfIfUpcIntent": casfConfIfUpcIntent,
       "casfConfIfBcDefault": casfConfIfBcDefault,
       "casfConfIfCledSpvcDeModeDef": casfConfIfCledSpvcDeModeDef,
       "casfConfIfCledSpvcClpModeDef": casfConfIfCledSpvcClpModeDef,
       "casfFrCounts": casfFrCounts,
       "casfVcCountTable": casfVcCountTable,
       "casfVcCountEntry": casfVcCountEntry,
       "casfVcCountReceivedFrames": casfVcCountReceivedFrames,
       "casfVcCountReceivedOctets": casfVcCountReceivedOctets,
       "casfVcCountReceivedFECNs": casfVcCountReceivedFECNs,
       "casfVcCountReceivedBECNs": casfVcCountReceivedBECNs,
       "casfVcCountReceivedDEs": casfVcCountReceivedDEs,
       "casfVcCountInDiscards": casfVcCountInDiscards,
       "casfVcCountOutDiscards": casfVcCountOutDiscards,
       "casfVcCountSentFrames": casfVcCountSentFrames,
       "casfVcCountSentOctets": casfVcCountSentOctets,
       "casfVcCountSentFECNs": casfVcCountSentFECNs,
       "casfVcCountSentBECNs": casfVcCountSentBECNs,
       "casfVcCountSentDEs": casfVcCountSentDEs,
       "casfVcCountTaggedFECNs": casfVcCountTaggedFECNs,
       "casfVcCountTaggedBECNs": casfVcCountTaggedBECNs,
       "casfVcCountTaggedDEs": casfVcCountTaggedDEs,
       "casfVcIwfCountTable": casfVcIwfCountTable,
       "casfVcIwfCountEntry": casfVcIwfCountEntry,
       "casfVcIwfCountInUnknownProts": casfVcIwfCountInUnknownProts,
       "casfVcIwfCountOutUnknownProts": casfVcIwfCountOutUnknownProts,
       "casfVcIwfCountReassemblyTimeouts": casfVcIwfCountReassemblyTimeouts,
       "casfVcIwfCountLengthErrors": casfVcIwfCountLengthErrors,
       "casfVcIwfCountCrcErrors": casfVcIwfCountCrcErrors,
       "casfVcIwfCountTotalDiscardFrames": casfVcIwfCountTotalDiscardFrames,
       "casfMapping": casfMapping,
       "casfFAMapTable": casfFAMapTable,
       "casfFAMapEntry": casfFAMapEntry,
       "casfFAMapDlci": casfFAMapDlci,
       "casfFAMapInternalAtmInterface": casfFAMapInternalAtmInterface,
       "casfFAMapInternalAtmVpi": casfFAMapInternalAtmVpi,
       "casfFAMapInternalAtmVci": casfFAMapInternalAtmVci,
       "casfAFMapTable": casfAFMapTable,
       "casfAFMapEntry": casfAFMapEntry,
       "casfAFMapAtmVpi": casfAFMapAtmVpi,
       "casfAFMapAtmVci": casfAFMapAtmVci,
       "casfAFMapFrIndex": casfAFMapFrIndex,
       "casfAFMapFrDlci": casfAFMapFrDlci,
       "ciscoAtmSFrIwfMIBConformance": ciscoAtmSFrIwfMIBConformance,
       "ciscoAtmSFrIwfMIBCompliances": ciscoAtmSFrIwfMIBCompliances,
       "ciscoAtmSFrIwfMIBCompliance": ciscoAtmSFrIwfMIBCompliance,
       "ciscoAtmSFrIwfMIBGroups": ciscoAtmSFrIwfMIBGroups,
       "ciscoAtmSFrIwfConfConnGroup": ciscoAtmSFrIwfConfConnGroup,
       "ciscoAtmSFrIwfLmiGroup": ciscoAtmSFrIwfLmiGroup,
       "ciscoAtmSFrIwfConfIfGroup": ciscoAtmSFrIwfConfIfGroup,
       "ciscoAtmSFrIwfVcStatsGroup": ciscoAtmSFrIwfVcStatsGroup,
       "ciscoAtmSFrIwfVcIwStatsGroup": ciscoAtmSFrIwfVcIwStatsGroup,
       "ciscoAtmSFrIwfMappingGroup": ciscoAtmSFrIwfMappingGroup}
)
