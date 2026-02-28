# SNMP MIB module (CISCO-IETF-PW-ATM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-PW-ATM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:33:38 2026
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

(AtmVcIdentifier,
 AtmVpIdentifier) = mibBuilder.importSymbols(
    "ATM-TC-MIB",
    "AtmVcIdentifier",
    "AtmVpIdentifier")

(cpwVcIndex,) = mibBuilder.importSymbols(
    "CISCO-IETF-PW-MIB",
    "cpwVcIndex")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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

cpwVcAtmMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000)
)
if mibBuilder.loadTexts:
    cpwVcAtmMIB.setRevisions(
        ("2005-04-19 12:00",
         "2003-02-16 12:00")
    )
if mibBuilder.loadTexts:
    cpwVcAtmMIB.setLastUpdated("200504191200Z")
if mibBuilder.loadTexts:
    cpwVcAtmMIB.setOrganization("Cisco Systems, Inc")
if mibBuilder.loadTexts:
    cpwVcAtmMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    cpwVcAtmMIB.setDescription("This MIB contains managed object definitions for Pseudo Wire emulation of ATM over Packet Switched Networks(PSN). This MIB reports to the PW-MIB. The PW-MIB contains structures and MIB associations generic to Pseudo-Wire Virtual Circuit (VC) emulation. VC-specific MIBs (such as this) contain config and stats for specific VC types.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CpwVcAtmNotifications_ObjectIdentity = ObjectIdentity
cpwVcAtmNotifications = _CpwVcAtmNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 0)
)
_CpwVcAtmObjects_ObjectIdentity = ObjectIdentity
cpwVcAtmObjects = _CpwVcAtmObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1)
)
_CpwVcAtmTable_Object = MibTable
cpwVcAtmTable = _CpwVcAtmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1)
)
if mibBuilder.loadTexts:
    cpwVcAtmTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcAtmTable.setDescription("This table specifies the information for an ATM interface, VC, VP to be carried over PSN.")
_CpwVcAtmEntry_Object = MibTableRow
cpwVcAtmEntry = _CpwVcAtmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1)
)
cpwVcAtmEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
)
if mibBuilder.loadTexts:
    cpwVcAtmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcAtmEntry.setDescription("A row in this table represents an ATM interface, VC, VP that needs to be adapted and carried over PSN. This table is indexed by CpwVcIndex in CISCO-IETF-PW-MIB.")
_CpwAtmIf_Type = InterfaceIndex
_CpwAtmIf_Object = MibTableColumn
cpwAtmIf = _CpwAtmIf_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 1),
    _CpwAtmIf_Type()
)
cpwAtmIf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmIf.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmIf.setDescription("The ATM Interface that receives cells from the ATM network.")
_CpwAtmVpi_Type = AtmVpIdentifier
_CpwAtmVpi_Object = MibTableColumn
cpwAtmVpi = _CpwAtmVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 2),
    _CpwAtmVpi_Type()
)
cpwAtmVpi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmVpi.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmVpi.setDescription("VPI value of this ATM VC.")
_CpwAtmVci_Type = AtmVcIdentifier
_CpwAtmVci_Object = MibTableColumn
cpwAtmVci = _CpwAtmVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 3),
    _CpwAtmVci_Type()
)
cpwAtmVci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmVci.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmVci.setDescription("VCI value of this ATM VC.")
_CpwAtmClpQosMapping_Type = TruthValue
_CpwAtmClpQosMapping_Object = MibTableColumn
cpwAtmClpQosMapping = _CpwAtmClpQosMapping_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 4),
    _CpwAtmClpQosMapping_Type()
)
cpwAtmClpQosMapping.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmClpQosMapping.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmClpQosMapping.setDescription("This Object indicates whether the CLP bits are considered when determining the value placed in the Quality of Service fields (e.g. EXP fields of the MPLS Label Stack) of the encapsulating protocol.")
_CpwAtmRowStatus_Type = RowStatus
_CpwAtmRowStatus_Object = MibTableColumn
cpwAtmRowStatus = _CpwAtmRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 5),
    _CpwAtmRowStatus_Type()
)
cpwAtmRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmRowStatus.setDescription("This Object is used to create, modify or delete a row in this table.")
_CpwAtmOamCellSupported_Type = TruthValue
_CpwAtmOamCellSupported_Object = MibTableColumn
cpwAtmOamCellSupported = _CpwAtmOamCellSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 6),
    _CpwAtmOamCellSupported_Type()
)
cpwAtmOamCellSupported.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmOamCellSupported.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmOamCellSupported.setDescription("This Object indicates whether OAM Cells are transported on this VC.")


class _CpwAtmQosScalingFactor_Type(Integer32):
    """Custom type cpwAtmQosScalingFactor based on Integer32"""
    defaultValue = 100


_CpwAtmQosScalingFactor_Type.__name__ = "Integer32"
_CpwAtmQosScalingFactor_Object = MibTableColumn
cpwAtmQosScalingFactor = _CpwAtmQosScalingFactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 7),
    _CpwAtmQosScalingFactor_Type()
)
cpwAtmQosScalingFactor.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmQosScalingFactor.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmQosScalingFactor.setDescription("This Object represents the scaling factor (% value) to be applied to ATM QoS rates when calculating QoS rates for the PSN domain . For example, in the cell transport mode the bandwidth needed in the PSN domain will be higher (since PSN Transport header, PW header, and optional control word have to transmitted with every cell), whereas in the AAL5 mode the bandwidth needed in PSN domain will be less since cell headers will be removed after reassembly.")
_CpwAtmCellPacking_Type = TruthValue
_CpwAtmCellPacking_Object = MibTableColumn
cpwAtmCellPacking = _CpwAtmCellPacking_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 8),
    _CpwAtmCellPacking_Type()
)
cpwAtmCellPacking.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmCellPacking.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmCellPacking.setDescription("This object is used to identify if the VC is configured to do Cell Packing.")
_CpwAtmMncp_Type = Integer32
_CpwAtmMncp_Object = MibTableColumn
cpwAtmMncp = _CpwAtmMncp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 9),
    _CpwAtmMncp_Type()
)
cpwAtmMncp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmMncp.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmMncp.setDescription("This object indicates the maximum number of cells that get packed in one packet.")
_CpwAtmPeerMncp_Type = Integer32
_CpwAtmPeerMncp_Object = MibTableColumn
cpwAtmPeerMncp = _CpwAtmPeerMncp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 10),
    _CpwAtmPeerMncp_Type()
)
cpwAtmPeerMncp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmPeerMncp.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmPeerMncp.setDescription("This Object represents the maximum number of cell that can be packed in one packet for peer interface.")


class _CpwAtmEncap_Type(Integer32):
    """Custom type cpwAtmEncap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("mpls", 1),
          ("l2tpv3", 2),
          ("unknown", 3))
    )


_CpwAtmEncap_Type.__name__ = "Integer32"
_CpwAtmEncap_Object = MibTableColumn
cpwAtmEncap = _CpwAtmEncap_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 11),
    _CpwAtmEncap_Type()
)
cpwAtmEncap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmEncap.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmEncap.setDescription("This object indicates if the packet going on the pseudowire is mpls or l2tpv3 encapsulated.")
_CpwAtmMcptTimeout_Type = Integer32
_CpwAtmMcptTimeout_Object = MibTableColumn
cpwAtmMcptTimeout = _CpwAtmMcptTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 1, 1, 12),
    _CpwAtmMcptTimeout_Type()
)
cpwAtmMcptTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwAtmMcptTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmMcptTimeout.setDescription("This Object represents which MCPT timeout value.")
_CpwVcAtmPerfTable_Object = MibTable
cpwVcAtmPerfTable = _CpwVcAtmPerfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2)
)
if mibBuilder.loadTexts:
    cpwVcAtmPerfTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcAtmPerfTable.setDescription("This table specifies performance-related attributes for an ATM vc, vp and the interface.")
_CpwVcAtmPerfEntry_Object = MibTableRow
cpwVcAtmPerfEntry = _CpwVcAtmPerfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cpwVcAtmPerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcAtmPerfEntry.setDescription("A row in this table represents an ATM interface, VC, VP that needs to be adapted and carried over PSN. This table is indexed by CpwVcIndex in CISCO-IETF-PW-MIB.")
_CpwAtmCellsReceived_Type = Counter32
_CpwAtmCellsReceived_Object = MibTableColumn
cpwAtmCellsReceived = _CpwAtmCellsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 1),
    _CpwAtmCellsReceived_Type()
)
cpwAtmCellsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmCellsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmCellsReceived.setDescription("This object can be used to obtain the information on the number of cells that were received and sent to the PSN.")
_CpwAtmCellsSent_Type = Counter32
_CpwAtmCellsSent_Object = MibTableColumn
cpwAtmCellsSent = _CpwAtmCellsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 2),
    _CpwAtmCellsSent_Type()
)
cpwAtmCellsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmCellsSent.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmCellsSent.setDescription("This object can be used to obtain the information on the number of cells that were received from the PSN and sent over the ATM network.")
_CpwAtmCellsRejected_Type = Counter32
_CpwAtmCellsRejected_Object = MibTableColumn
cpwAtmCellsRejected = _CpwAtmCellsRejected_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 3),
    _CpwAtmCellsRejected_Type()
)
cpwAtmCellsRejected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmCellsRejected.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmCellsRejected.setDescription("This Object indicates the number of cells that were rejected by this VC because of policing.")
_CpwAtmCellsTagged_Type = Counter32
_CpwAtmCellsTagged_Object = MibTableColumn
cpwAtmCellsTagged = _CpwAtmCellsTagged_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 4),
    _CpwAtmCellsTagged_Type()
)
cpwAtmCellsTagged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmCellsTagged.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmCellsTagged.setDescription("This Object indicates the number of cells that were Tagged.")
_CpwAtmHCCellsReceived_Type = Counter64
_CpwAtmHCCellsReceived_Object = MibTableColumn
cpwAtmHCCellsReceived = _CpwAtmHCCellsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 5),
    _CpwAtmHCCellsReceived_Type()
)
cpwAtmHCCellsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmHCCellsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmHCCellsReceived.setDescription("High Capacity counter for the number of cells that were received by this VC.")
_CpwAtmHCCellsRejected_Type = Counter64
_CpwAtmHCCellsRejected_Object = MibTableColumn
cpwAtmHCCellsRejected = _CpwAtmHCCellsRejected_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 6),
    _CpwAtmHCCellsRejected_Type()
)
cpwAtmHCCellsRejected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmHCCellsRejected.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmHCCellsRejected.setDescription("High Capacity counter for the number of cells that were rejected by this VC because of policing.")
_CpwAtmHCCellsTagged_Type = Counter64
_CpwAtmHCCellsTagged_Object = MibTableColumn
cpwAtmHCCellsTagged = _CpwAtmHCCellsTagged_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 7),
    _CpwAtmHCCellsTagged_Type()
)
cpwAtmHCCellsTagged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmHCCellsTagged.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmHCCellsTagged.setDescription("High Capacity counter for the number of cells that were tagged")
_CpwAtmAvgCellsPacked_Type = Counter32
_CpwAtmAvgCellsPacked_Object = MibTableColumn
cpwAtmAvgCellsPacked = _CpwAtmAvgCellsPacked_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 8),
    _CpwAtmAvgCellsPacked_Type()
)
cpwAtmAvgCellsPacked.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmAvgCellsPacked.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmAvgCellsPacked.setDescription("It indicates the Average number of cells that were received in one packet.")
_CpwAtmPktsReceived_Type = Counter32
_CpwAtmPktsReceived_Object = MibTableColumn
cpwAtmPktsReceived = _CpwAtmPktsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 9),
    _CpwAtmPktsReceived_Type()
)
cpwAtmPktsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmPktsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmPktsReceived.setDescription("This object can be used to obtain the information on the number of packets that were received and sent to the PSN.")
_CpwAtmPktsSent_Type = Counter32
_CpwAtmPktsSent_Object = MibTableColumn
cpwAtmPktsSent = _CpwAtmPktsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 10),
    _CpwAtmPktsSent_Type()
)
cpwAtmPktsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmPktsSent.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmPktsSent.setDescription("This object indicates the number of packets that were sent to the atm network.")
_CpwAtmPktsRejected_Type = Counter32
_CpwAtmPktsRejected_Object = MibTableColumn
cpwAtmPktsRejected = _CpwAtmPktsRejected_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 1, 2, 1, 11),
    _CpwAtmPktsRejected_Type()
)
cpwAtmPktsRejected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwAtmPktsRejected.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmPktsRejected.setDescription("This object indicates the number of packets that were rejected because of Policing.")
_CpwVcAtmConformance_ObjectIdentity = ObjectIdentity
cpwVcAtmConformance = _CpwVcAtmConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 2)
)
_CpwVcAtmGroups_ObjectIdentity = ObjectIdentity
cpwVcAtmGroups = _CpwVcAtmGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 2, 1)
)
_CpwVcAtmCompliances_ObjectIdentity = ObjectIdentity
cpwVcAtmCompliances = _CpwVcAtmCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 2, 2)
)
cpwVcAtmEntry.registerAugmentions(
    ("CISCO-IETF-PW-ATM-MIB",
     "cpwVcAtmPerfEntry")
)
cpwVcAtmPerfEntry.setIndexNames(*cpwVcAtmEntry.getIndexNames())

# Managed Objects groups

cpwVcAtmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 2, 1, 1)
)
cpwVcAtmGroup.setObjects(
      *(("CISCO-IETF-PW-ATM-MIB", "cpwAtmIf"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmVpi"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmVci"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmRowStatus"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmClpQosMapping"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmOamCellSupported"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmQosScalingFactor"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmCellPacking"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmMncp"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmPeerMncp"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmEncap"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmMcptTimeout"))
)
if mibBuilder.loadTexts:
    cpwVcAtmGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcAtmGroup.setDescription("Collection of objects for basic ATM PW outbound config.")

cpwAtmPerfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 2, 1, 2)
)
cpwAtmPerfGroup.setObjects(
      *(("CISCO-IETF-PW-ATM-MIB", "cpwAtmCellsReceived"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmCellsSent"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmCellsRejected"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmCellsTagged"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmHCCellsReceived"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmHCCellsRejected"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmHCCellsTagged"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmPktsReceived"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmPktsSent"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmPktsRejected"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmAvgCellsPacked"))
)
if mibBuilder.loadTexts:
    cpwAtmPerfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwAtmPerfGroup.setDescription("Collection of objects counting various outbound ATM PW statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cpwVcAtmModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 9000, 2, 2, 1)
)
cpwVcAtmModuleCompliance.setObjects(
      *(("CISCO-IETF-PW-ATM-MIB", "cpwVcAtmGroup"),
        ("CISCO-IETF-PW-ATM-MIB", "cpwAtmPerfGroup"))
)
if mibBuilder.loadTexts:
    cpwVcAtmModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpwVcAtmModuleCompliance.setDescription("The compliance statement for agent that support PW ATM.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-PW-ATM-MIB",
    **{"cpwVcAtmMIB": cpwVcAtmMIB,
       "cpwVcAtmNotifications": cpwVcAtmNotifications,
       "cpwVcAtmObjects": cpwVcAtmObjects,
       "cpwVcAtmTable": cpwVcAtmTable,
       "cpwVcAtmEntry": cpwVcAtmEntry,
       "cpwAtmIf": cpwAtmIf,
       "cpwAtmVpi": cpwAtmVpi,
       "cpwAtmVci": cpwAtmVci,
       "cpwAtmClpQosMapping": cpwAtmClpQosMapping,
       "cpwAtmRowStatus": cpwAtmRowStatus,
       "cpwAtmOamCellSupported": cpwAtmOamCellSupported,
       "cpwAtmQosScalingFactor": cpwAtmQosScalingFactor,
       "cpwAtmCellPacking": cpwAtmCellPacking,
       "cpwAtmMncp": cpwAtmMncp,
       "cpwAtmPeerMncp": cpwAtmPeerMncp,
       "cpwAtmEncap": cpwAtmEncap,
       "cpwAtmMcptTimeout": cpwAtmMcptTimeout,
       "cpwVcAtmPerfTable": cpwVcAtmPerfTable,
       "cpwVcAtmPerfEntry": cpwVcAtmPerfEntry,
       "cpwAtmCellsReceived": cpwAtmCellsReceived,
       "cpwAtmCellsSent": cpwAtmCellsSent,
       "cpwAtmCellsRejected": cpwAtmCellsRejected,
       "cpwAtmCellsTagged": cpwAtmCellsTagged,
       "cpwAtmHCCellsReceived": cpwAtmHCCellsReceived,
       "cpwAtmHCCellsRejected": cpwAtmHCCellsRejected,
       "cpwAtmHCCellsTagged": cpwAtmHCCellsTagged,
       "cpwAtmAvgCellsPacked": cpwAtmAvgCellsPacked,
       "cpwAtmPktsReceived": cpwAtmPktsReceived,
       "cpwAtmPktsSent": cpwAtmPktsSent,
       "cpwAtmPktsRejected": cpwAtmPktsRejected,
       "cpwVcAtmConformance": cpwVcAtmConformance,
       "cpwVcAtmGroups": cpwVcAtmGroups,
       "cpwVcAtmGroup": cpwVcAtmGroup,
       "cpwAtmPerfGroup": cpwAtmPerfGroup,
       "cpwVcAtmCompliances": cpwVcAtmCompliances,
       "cpwVcAtmModuleCompliance": cpwVcAtmModuleCompliance}
)
