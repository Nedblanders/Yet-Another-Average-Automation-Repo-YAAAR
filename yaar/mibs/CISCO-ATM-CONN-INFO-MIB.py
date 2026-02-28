# SNMP MIB module (CISCO-ATM-CONN-INFO-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-CONN-INFO-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:58 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoAtmConnInfoMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999)
)
if mibBuilder.loadTexts:
    ciscoAtmConnInfoMIB.setRevisions(
        ("2003-06-16 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAtmConnInfoMIB.setLastUpdated("200306160000Z")
if mibBuilder.loadTexts:
    ciscoAtmConnInfoMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmConnInfoMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmConnInfoMIB.setDescription("The MIB module for providing the parameters configured on an ATM interface. Terminologies used: SVC : Switched Virtual Channel SPVC : Soft Permanent Virtual Circuit SPVP : Soft Permanent Virtual Path SVPC : Switched Virtual Path Connection DAX : Connection with endpoints on the same ATM switch P2p : Point-to-point connection P2mp : Point-to-multi-point connection Root : The root of point-to-multipoint connection, which is associated with a VPI/VCI Leaf : Usually one point-to-multipoint connection consists of one root and one or more leaves. Leaf is the branch point for point to multipoint connection that is associated with a VPI/VCI Party: One or more party is associated with each leaf, all parties are associated with the same VPI/VCI that its leaf belongs to Source Via Node Destination ------- ------- ------- A| |B C| |D E| |F --+-----+----------+-----+------------+-----+-- | | | | | | ------- ------- ------- Each active connection has two terminating endpoints. In the above diagram, Endpoints A and F are terminating. Of these the master endpoint of the connection initiates the routing of the call and is considered the calling party. The slave endpoint is the called party which receives calls and is the destination of a call. Any endpoints that are created either on Via nodes or on the node with the terminating endpoint in order to have a complete connections between endpoints A and F are said to be intermediate endpoints. In the above diagram, endpoints B, C, D and E are intermediate endpoints. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CaciGeneralConnEPCategory(TextualConvention, Integer32):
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
        *(("caciP2p", 1),
          ("caciP2mpR", 2),
          ("caciP2mpL", 3),
          ("caciP2mpPty", 4))
    )

    if mibBuilder.loadTexts:
        description = "General category for connection or endpoint types supported on the switch. caciP2p : Point to point connection caciP2mpR : Point to multi point root connection caciP2mpL : Point to multi point leaf connection caciP2mpPty: Point to multi point party connection"


class CaciP2pConnCategory(TextualConvention, Integer32):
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
        *(("caciP2pSvcc", 1),
          ("caciP2pSvpc", 2),
          ("caciP2pSpvcD", 3),
          ("caciP2pSpvpD", 4),
          ("caciP2pSpvcR", 5),
          ("caciP2pSpvpR", 6))
    )

    if mibBuilder.loadTexts:
        description = "The connection category. caciP2pSvcc : Point to point Svc connection caciP2pSvpc : Point to point Svpc connection caciP2pSpvcD: Point to point Spvc DAX connection caciP2pSpvpD: Point to point Spvp DAX connection caciP2pSpvcR: Point to point SPVC Routed connection caciP2pSpvpR: Point to point Spvp Routed connection"


class CaciP2pEndpointCategory(TextualConvention, Integer32):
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
        *(("caciP2pSpvcRPEP", 1),
          ("caciP2pSpvcRNPEP", 2),
          ("caciP2pSpvpRPEP", 3),
          ("caciP2pSpvpRNPEP", 4),
          ("caciP2pSpvcDEP", 5),
          ("caciP2pSpvpDEP", 6))
    )

    if mibBuilder.loadTexts:
        description = "The terminating endpoint category. caciP2pSpvcRPEP : Point to point Spvc Routed Persistent endpoint caciP2pSpvcRNPEP: Point to point Spvc Routed Non-persistent endpoint caciP2pSpvpRPEP : Point to point Spvp Routed Persistent endpoint caciP2pSpvpRNPEP: Point to point Spvp Routed Non-persistent endpoint caciP2pSpvcDEP : Point to point Spvc DAX endpoint caciP2pSpvpDEP : Point to point Spvp DAX endpoint"


class CaciP2pIntEndpointCategory(TextualConvention, Integer32):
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
        *(("caciP2pSvccIntEP", 1),
          ("caciP2pSvpcIntEP", 2),
          ("caciP2pSpvcRIntEP", 3),
          ("caciP2pSpvpRIntEP", 4))
    )

    if mibBuilder.loadTexts:
        description = "The intermediate endpoint category. caciP2pSvccIntEP : Point to point Svc intermediate endpoint caciP2pSvpcIntEP : Point to point Svpc intermediate endpoint caciP2pSpvcRIntEP: Point to point Spvc Routed intermediate endpoint caciP2pSpvpRIntEP: Point to point Spvp Routed intermediate endpoint"


class CaciP2mpConnCategory(TextualConvention, Integer32):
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
              16)
        )
    )
    namedValues = NamedValues(
        *(("caciP2mpSvcRoot", 1),
          ("caciP2mpSvcLeaf", 2),
          ("caciP2mpSvcParty", 3),
          ("caciP2mpSvpcRoot", 4),
          ("caciP2mpSvpcLeaf", 5),
          ("caciP2mpSvpcParty", 6),
          ("caciP2mpSpvcP", 7),
          ("caciP2mpSpvcNP", 8),
          ("caciP2mpSpvcAct", 9),
          ("caciP2mpSpvpP", 10),
          ("caciP2mpSpvpNP", 11),
          ("caciP2mpSpvpAct", 12),
          ("caciP2mpSpvcPaP", 13),
          ("caciP2mpSpvcPaAct", 14),
          ("caciP2mpSpvpPaP", 15),
          ("caciP2mpSpvpPaAct", 16))
    )

    if mibBuilder.loadTexts:
        description = "The point to multipoint connection category. caciP2mpSvcRoot : Point to multipoint Svc root connection caciP2mpSvcLeaf : Point to multipoint Svc leaf connection caciP2mpSvcParty : Point to multipoint Svc party connection caciP2mpSvpcRoot : Point to multipoint Svpc root connection caciP2mpSvpcLeaf : Point to multipoint Svpc leaf connection caciP2mpSvpcParty: Point to multipoint Svpc party connection caciP2mpSpvcP : Point to multipoint Spvc persistent connection caciP2mpSpvcNP : Point to multipoint Spvc non-persistent connection caciP2mpSpvcAct : Point to multipoint Spvc Active connection caciP2mpSpvpP : Point to multipoint Spvp persistent connection caciP2mpSpvpNP : Point to multipoint Spvp non-persistent connection caciP2mpSpvpAct : Point to multipoint Spvp active connection caciP2mpSpvcPaP : Point to multipoint Spvc party persistent connection caciP2mpSpvcPaAct: Point to multipoint Spvc party active connection caciP2mpSpvpPaP : Point to multipoint Spvp party persistent connection caciP2mpSpvpPaAct: Point to multipoint Spvp party active connection"


class CaciATMEndpointCategory(TextualConvention, Integer32):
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
        *(("caciTotalSpvc", 1),
          ("caciP2pTotalInt", 2),
          ("caciTotalMaster", 3),
          ("caciTotalSlave", 4))
    )

    if mibBuilder.loadTexts:
        description = "The connection category. caciTotalSpvc : Total SPVC endpoints configured on the ATM switch caciP2pTotalInt : Total intermediate endpoints configured on the ATM switch caciTotalMaster : Total master endpoints configured on the ATM switch caciTotalSlave : Total slave endpoints configured on the ATM switch"


# MIB Managed Objects in the order of their OIDs

_CaciMIBNotifications_ObjectIdentity = ObjectIdentity
caciMIBNotifications = _CaciMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 0)
)
_CaciMIBObjects_ObjectIdentity = ObjectIdentity
caciMIBObjects = _CaciMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1)
)
_CaciAtmConnInfo_ObjectIdentity = ObjectIdentity
caciAtmConnInfo = _CaciAtmConnInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1)
)
_CaciIfInfo_ObjectIdentity = ObjectIdentity
caciIfInfo = _CaciIfInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1)
)
_CaciConnInfoTable_Object = MibTable
caciConnInfoTable = _CaciConnInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    caciConnInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    caciConnInfoTable.setDescription("The Connection Statistics table. This table has the number of connections per interface.")
_CaciConnInfoEntry_Object = MibTableRow
caciConnInfoEntry = _CaciConnInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 1)
)
caciConnInfoEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-CONN-INFO-MIB", "caciGeneralConnEPCategory"),
)
if mibBuilder.loadTexts:
    caciConnInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    caciConnInfoEntry.setDescription("An entry in the caciConnInfoTable. Each entry in ifTable with ifType values: atm(37), atmLogical(80) or atmVirtual(149) has an associated entry in this table.")
_CaciGeneralConnEPCategory_Type = CaciGeneralConnEPCategory
_CaciGeneralConnEPCategory_Object = MibTableColumn
caciGeneralConnEPCategory = _CaciGeneralConnEPCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 1, 1),
    _CaciGeneralConnEPCategory_Type()
)
caciGeneralConnEPCategory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caciGeneralConnEPCategory.setStatus("current")
if mibBuilder.loadTexts:
    caciGeneralConnEPCategory.setDescription("The general connection or endpoint category on this ATM switch.")
_CaciNumUsedConns_Type = Gauge32
_CaciNumUsedConns_Object = MibTableColumn
caciNumUsedConns = _CaciNumUsedConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 1, 2),
    _CaciNumUsedConns_Type()
)
caciNumUsedConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caciNumUsedConns.setStatus("current")
if mibBuilder.loadTexts:
    caciNumUsedConns.setDescription("This object specifies the total number of used connections of type caciGeneralConnEPCategory on this interface.")
_CaciP2pConns_ObjectIdentity = ObjectIdentity
caciP2pConns = _CaciP2pConns_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 2)
)
_CaciP2pConnTable_Object = MibTable
caciP2pConnTable = _CaciP2pConnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    caciP2pConnTable.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pConnTable.setDescription("The table contains number of connection per CaciP2pConnCategory.")
_CaciP2pConnEntry_Object = MibTableRow
caciP2pConnEntry = _CaciP2pConnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 2, 1, 1)
)
caciP2pConnEntry.setIndexNames(
    (0, "CISCO-ATM-CONN-INFO-MIB", "caciP2pConnectionCategory"),
)
if mibBuilder.loadTexts:
    caciP2pConnEntry.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pConnEntry.setDescription("An entry in the table specifying the number of connections for the corresponding CaciP2pConnCategory.")
_CaciP2pConnectionCategory_Type = CaciP2pConnCategory
_CaciP2pConnectionCategory_Object = MibTableColumn
caciP2pConnectionCategory = _CaciP2pConnectionCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 2, 1, 1, 1),
    _CaciP2pConnectionCategory_Type()
)
caciP2pConnectionCategory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caciP2pConnectionCategory.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pConnectionCategory.setDescription("The connection category.")
_CaciP2pTotalConns_Type = Gauge32
_CaciP2pTotalConns_Object = MibTableColumn
caciP2pTotalConns = _CaciP2pTotalConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 2, 1, 1, 2),
    _CaciP2pTotalConns_Type()
)
caciP2pTotalConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caciP2pTotalConns.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pTotalConns.setDescription("The total number of P2p connections of type CaciP2pConnCategory configured on this ATM switch.")
_CaciP2pEndpoints_ObjectIdentity = ObjectIdentity
caciP2pEndpoints = _CaciP2pEndpoints_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 3)
)
_CaciP2pEndpointTable_Object = MibTable
caciP2pEndpointTable = _CaciP2pEndpointTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    caciP2pEndpointTable.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pEndpointTable.setDescription("The table contains number of endpoints per CaciP2pEndpointCategory.")
_CaciP2pEndpointEntry_Object = MibTableRow
caciP2pEndpointEntry = _CaciP2pEndpointEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 3, 1, 1)
)
caciP2pEndpointEntry.setIndexNames(
    (0, "CISCO-ATM-CONN-INFO-MIB", "caciP2pEndptCategory"),
)
if mibBuilder.loadTexts:
    caciP2pEndpointEntry.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pEndpointEntry.setDescription("An entry in the table specifying the number of endpoints for the corresponding CaciP2pEndpointCategory.")
_CaciP2pEndptCategory_Type = CaciP2pEndpointCategory
_CaciP2pEndptCategory_Object = MibTableColumn
caciP2pEndptCategory = _CaciP2pEndptCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 3, 1, 1, 1),
    _CaciP2pEndptCategory_Type()
)
caciP2pEndptCategory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caciP2pEndptCategory.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pEndptCategory.setDescription("The point to point endpoint category.")
_CaciP2pTotalConfEndpoints_Type = Gauge32
_CaciP2pTotalConfEndpoints_Object = MibTableColumn
caciP2pTotalConfEndpoints = _CaciP2pTotalConfEndpoints_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 3, 1, 1, 2),
    _CaciP2pTotalConfEndpoints_Type()
)
caciP2pTotalConfEndpoints.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caciP2pTotalConfEndpoints.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pTotalConfEndpoints.setDescription("The number of total P2p enpoints of type CaciP2pEndpointCategory configured on this ATM switch.")
_CaciP2pIntEndpoints_ObjectIdentity = ObjectIdentity
caciP2pIntEndpoints = _CaciP2pIntEndpoints_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 4)
)
_CaciP2pIntEndpointTable_Object = MibTable
caciP2pIntEndpointTable = _CaciP2pIntEndpointTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    caciP2pIntEndpointTable.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pIntEndpointTable.setDescription("The table contains number of endpoints per CaciP2pIntEndpointCategory.")
_CaciP2pIntEndpointEntry_Object = MibTableRow
caciP2pIntEndpointEntry = _CaciP2pIntEndpointEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 4, 1, 1)
)
caciP2pIntEndpointEntry.setIndexNames(
    (0, "CISCO-ATM-CONN-INFO-MIB", "caciP2pIntEndptCategory"),
)
if mibBuilder.loadTexts:
    caciP2pIntEndpointEntry.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pIntEndpointEntry.setDescription("An entry in the table specifying the number of endpoints for the corresponding CaciP2pIntEndpointCategory.")
_CaciP2pIntEndptCategory_Type = CaciP2pIntEndpointCategory
_CaciP2pIntEndptCategory_Object = MibTableColumn
caciP2pIntEndptCategory = _CaciP2pIntEndptCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 4, 1, 1, 1),
    _CaciP2pIntEndptCategory_Type()
)
caciP2pIntEndptCategory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caciP2pIntEndptCategory.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pIntEndptCategory.setDescription("The point to point intermediate endpoint category.")
_CaciP2pTotalIntEndpoints_Type = Gauge32
_CaciP2pTotalIntEndpoints_Object = MibTableColumn
caciP2pTotalIntEndpoints = _CaciP2pTotalIntEndpoints_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 4, 1, 1, 2),
    _CaciP2pTotalIntEndpoints_Type()
)
caciP2pTotalIntEndpoints.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caciP2pTotalIntEndpoints.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pTotalIntEndpoints.setDescription("The total number of P2p intermediate enpoints of type CaciP2pIntEndpointCategory present on this ATM switch.")
_CaciP2mpConns_ObjectIdentity = ObjectIdentity
caciP2mpConns = _CaciP2mpConns_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 5)
)
_CaciP2mpConnTable_Object = MibTable
caciP2mpConnTable = _CaciP2mpConnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    caciP2mpConnTable.setStatus("current")
if mibBuilder.loadTexts:
    caciP2mpConnTable.setDescription("The table contains number of connection per CaciP2mpConnCategory.")
_CaciP2mpConnEntry_Object = MibTableRow
caciP2mpConnEntry = _CaciP2mpConnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 5, 1, 1)
)
caciP2mpConnEntry.setIndexNames(
    (0, "CISCO-ATM-CONN-INFO-MIB", "caciP2mpConnectionCategory"),
)
if mibBuilder.loadTexts:
    caciP2mpConnEntry.setStatus("current")
if mibBuilder.loadTexts:
    caciP2mpConnEntry.setDescription("An entry in the table specifying the number of connections for the corresponding CaciP2mpConnCategory.")
_CaciP2mpConnectionCategory_Type = CaciP2mpConnCategory
_CaciP2mpConnectionCategory_Object = MibTableColumn
caciP2mpConnectionCategory = _CaciP2mpConnectionCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 5, 1, 1, 1),
    _CaciP2mpConnectionCategory_Type()
)
caciP2mpConnectionCategory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caciP2mpConnectionCategory.setStatus("current")
if mibBuilder.loadTexts:
    caciP2mpConnectionCategory.setDescription("The point to multi point connection category.")
_CaciP2mpTotalConfConns_Type = Gauge32
_CaciP2mpTotalConfConns_Object = MibTableColumn
caciP2mpTotalConfConns = _CaciP2mpTotalConfConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 5, 1, 1, 2),
    _CaciP2mpTotalConfConns_Type()
)
caciP2mpTotalConfConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caciP2mpTotalConfConns.setStatus("current")
if mibBuilder.loadTexts:
    caciP2mpTotalConfConns.setDescription("The total number of P2mp connections of type CaciP2mpConnCategory configured on this ATM switch.")
_CaciGeneric_ObjectIdentity = ObjectIdentity
caciGeneric = _CaciGeneric_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 6)
)
_CaciP2pTotalConfConns_Type = Unsigned32
_CaciP2pTotalConfConns_Object = MibScalar
caciP2pTotalConfConns = _CaciP2pTotalConfConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 6, 1),
    _CaciP2pTotalConfConns_Type()
)
caciP2pTotalConfConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caciP2pTotalConfConns.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pTotalConfConns.setDescription("This object specifies the total point to point connections that are configured on this ATM switch.")
_CaciP2pMaxPossibleConns_Type = Unsigned32
_CaciP2pMaxPossibleConns_Object = MibScalar
caciP2pMaxPossibleConns = _CaciP2pMaxPossibleConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 6, 2),
    _CaciP2pMaxPossibleConns_Type()
)
caciP2pMaxPossibleConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caciP2pMaxPossibleConns.setStatus("current")
if mibBuilder.loadTexts:
    caciP2pMaxPossibleConns.setDescription("This object specifies the upper limit of the point to point and point to multipoint connections that are allowed to be configured on this ATM switch.")
_CaciMaxPossibleEndpoints_Type = Unsigned32
_CaciMaxPossibleEndpoints_Object = MibScalar
caciMaxPossibleEndpoints = _CaciMaxPossibleEndpoints_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 6, 3),
    _CaciMaxPossibleEndpoints_Type()
)
caciMaxPossibleEndpoints.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caciMaxPossibleEndpoints.setStatus("current")
if mibBuilder.loadTexts:
    caciMaxPossibleEndpoints.setDescription("This object specifies the upper limit of all the possible endpoints that are allowed to be configured on this ATM switch.")
_CaciGenericEndpointTable_Object = MibTable
caciGenericEndpointTable = _CaciGenericEndpointTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 6, 4)
)
if mibBuilder.loadTexts:
    caciGenericEndpointTable.setStatus("current")
if mibBuilder.loadTexts:
    caciGenericEndpointTable.setDescription("The table contains number of connection per CaciATMEndpointCategory.")
_CaciGenericEndpointEntry_Object = MibTableRow
caciGenericEndpointEntry = _CaciGenericEndpointEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 6, 4, 1)
)
caciGenericEndpointEntry.setIndexNames(
    (0, "CISCO-ATM-CONN-INFO-MIB", "caciATMEndpointCategory"),
)
if mibBuilder.loadTexts:
    caciGenericEndpointEntry.setStatus("current")
if mibBuilder.loadTexts:
    caciGenericEndpointEntry.setDescription("An entry in the table specifying the number of connections for the corresponding CaciATMEndpointCategory.")
_CaciATMEndpointCategory_Type = CaciATMEndpointCategory
_CaciATMEndpointCategory_Object = MibTableColumn
caciATMEndpointCategory = _CaciATMEndpointCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 6, 4, 1, 1),
    _CaciATMEndpointCategory_Type()
)
caciATMEndpointCategory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caciATMEndpointCategory.setStatus("current")
if mibBuilder.loadTexts:
    caciATMEndpointCategory.setDescription("Endpoint category corresponding to CaciATMEndpointCategory.")
_CaciTotalEndpoints_Type = Gauge32
_CaciTotalEndpoints_Object = MibTableColumn
caciTotalEndpoints = _CaciTotalEndpoints_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 6, 4, 1, 2),
    _CaciTotalEndpoints_Type()
)
caciTotalEndpoints.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caciTotalEndpoints.setStatus("current")
if mibBuilder.loadTexts:
    caciTotalEndpoints.setDescription("The total number of endpoints of caciATMEndpointCategory configured on this ATM switch.")
_CiscoAtmConnInfoMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAtmConnInfoMIBConformance = _CiscoAtmConnInfoMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2)
)
_CiscoAtmConnInfoMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmConnInfoMIBCompliances = _CiscoAtmConnInfoMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 1)
)
_CiscoAtmConnInfoMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmConnInfoMIBGroups = _CiscoAtmConnInfoMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2)
)

# Managed Objects groups

ciscoConnInfoConfMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2, 1)
)
ciscoConnInfoConfMIBGroup.setObjects(
    ("CISCO-ATM-CONN-INFO-MIB", "caciNumUsedConns")
)
if mibBuilder.loadTexts:
    ciscoConnInfoConfMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoConnInfoConfMIBGroup.setDescription("Objects used for representing connection statistical details about an interface.")

ciscoP2pConnsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2, 2)
)
ciscoP2pConnsMIBGroup.setObjects(
    ("CISCO-ATM-CONN-INFO-MIB", "caciP2pTotalConns")
)
if mibBuilder.loadTexts:
    ciscoP2pConnsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoP2pConnsMIBGroup.setDescription("Objects used for representing the point to point connections of a particular CaP2pConnCategory.")

ciscoP2pEndpointsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2, 3)
)
ciscoP2pEndpointsMIBGroup.setObjects(
    ("CISCO-ATM-CONN-INFO-MIB", "caciP2pTotalConfEndpoints")
)
if mibBuilder.loadTexts:
    ciscoP2pEndpointsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoP2pEndpointsMIBGroup.setDescription("Objects used for representing the point to point endpoints of a particular CaP2pEndpointCategory.")

ciscoP2pIntEndpointsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2, 4)
)
ciscoP2pIntEndpointsMIBGroup.setObjects(
    ("CISCO-ATM-CONN-INFO-MIB", "caciP2pTotalIntEndpoints")
)
if mibBuilder.loadTexts:
    ciscoP2pIntEndpointsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoP2pIntEndpointsMIBGroup.setDescription("Objects used for representing the point to point intermediate endpoints of a particular CaP2pIntEndpointCategory.")

ciscoP2mpConnsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2, 5)
)
ciscoP2mpConnsMIBGroup.setObjects(
    ("CISCO-ATM-CONN-INFO-MIB", "caciP2mpTotalConfConns")
)
if mibBuilder.loadTexts:
    ciscoP2mpConnsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoP2mpConnsMIBGroup.setDescription("Objects used for representing the point to multi point connections of a particular CaP2mpConnCategory.")

ciscoTotalConnsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2, 6)
)
ciscoTotalConnsMIBGroup.setObjects(
      *(("CISCO-ATM-CONN-INFO-MIB", "caciP2pTotalConfConns"),
        ("CISCO-ATM-CONN-INFO-MIB", "caciP2pMaxPossibleConns"))
)
if mibBuilder.loadTexts:
    ciscoTotalConnsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTotalConnsMIBGroup.setDescription("Objects used for representing the total connections on the ATM switch.")

ciscoTotalEndpointsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2, 7)
)
ciscoTotalEndpointsMIBGroup.setObjects(
      *(("CISCO-ATM-CONN-INFO-MIB", "caciMaxPossibleEndpoints"),
        ("CISCO-ATM-CONN-INFO-MIB", "caciTotalEndpoints"))
)
if mibBuilder.loadTexts:
    ciscoTotalEndpointsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTotalEndpointsMIBGroup.setDescription("Objects used for representing the total endpoints on the ATM switch.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAtmConnInfoMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 1, 1)
)
ciscoAtmConnInfoMIBCompliance.setObjects(
      *(("CISCO-ATM-CONN-INFO-MIB", "ciscoConnInfoConfMIBGroup"),
        ("CISCO-ATM-CONN-INFO-MIB", "ciscoTotalConnsMIBGroup"),
        ("CISCO-ATM-CONN-INFO-MIB", "ciscoTotalEndpointsMIBGroup"),
        ("CISCO-ATM-CONN-INFO-MIB", "ciscoP2pConnsMIBGroup"),
        ("CISCO-ATM-CONN-INFO-MIB", "ciscoP2pEndpointsMIBGroup"),
        ("CISCO-ATM-CONN-INFO-MIB", "ciscoP2pIntEndpointsMIBGroup"),
        ("CISCO-ATM-CONN-INFO-MIB", "ciscoP2mpConnsMIBGroup"))
)
if mibBuilder.loadTexts:
    ciscoAtmConnInfoMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmConnInfoMIBCompliance.setDescription("The Compliance statement for ciscoAtm management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-CONN-INFO-MIB",
    **{"CaciGeneralConnEPCategory": CaciGeneralConnEPCategory,
       "CaciP2pConnCategory": CaciP2pConnCategory,
       "CaciP2pEndpointCategory": CaciP2pEndpointCategory,
       "CaciP2pIntEndpointCategory": CaciP2pIntEndpointCategory,
       "CaciP2mpConnCategory": CaciP2mpConnCategory,
       "CaciATMEndpointCategory": CaciATMEndpointCategory,
       "ciscoAtmConnInfoMIB": ciscoAtmConnInfoMIB,
       "caciMIBNotifications": caciMIBNotifications,
       "caciMIBObjects": caciMIBObjects,
       "caciAtmConnInfo": caciAtmConnInfo,
       "caciIfInfo": caciIfInfo,
       "caciConnInfoTable": caciConnInfoTable,
       "caciConnInfoEntry": caciConnInfoEntry,
       "caciGeneralConnEPCategory": caciGeneralConnEPCategory,
       "caciNumUsedConns": caciNumUsedConns,
       "caciP2pConns": caciP2pConns,
       "caciP2pConnTable": caciP2pConnTable,
       "caciP2pConnEntry": caciP2pConnEntry,
       "caciP2pConnectionCategory": caciP2pConnectionCategory,
       "caciP2pTotalConns": caciP2pTotalConns,
       "caciP2pEndpoints": caciP2pEndpoints,
       "caciP2pEndpointTable": caciP2pEndpointTable,
       "caciP2pEndpointEntry": caciP2pEndpointEntry,
       "caciP2pEndptCategory": caciP2pEndptCategory,
       "caciP2pTotalConfEndpoints": caciP2pTotalConfEndpoints,
       "caciP2pIntEndpoints": caciP2pIntEndpoints,
       "caciP2pIntEndpointTable": caciP2pIntEndpointTable,
       "caciP2pIntEndpointEntry": caciP2pIntEndpointEntry,
       "caciP2pIntEndptCategory": caciP2pIntEndptCategory,
       "caciP2pTotalIntEndpoints": caciP2pTotalIntEndpoints,
       "caciP2mpConns": caciP2mpConns,
       "caciP2mpConnTable": caciP2mpConnTable,
       "caciP2mpConnEntry": caciP2mpConnEntry,
       "caciP2mpConnectionCategory": caciP2mpConnectionCategory,
       "caciP2mpTotalConfConns": caciP2mpTotalConfConns,
       "caciGeneric": caciGeneric,
       "caciP2pTotalConfConns": caciP2pTotalConfConns,
       "caciP2pMaxPossibleConns": caciP2pMaxPossibleConns,
       "caciMaxPossibleEndpoints": caciMaxPossibleEndpoints,
       "caciGenericEndpointTable": caciGenericEndpointTable,
       "caciGenericEndpointEntry": caciGenericEndpointEntry,
       "caciATMEndpointCategory": caciATMEndpointCategory,
       "caciTotalEndpoints": caciTotalEndpoints,
       "ciscoAtmConnInfoMIBConformance": ciscoAtmConnInfoMIBConformance,
       "ciscoAtmConnInfoMIBCompliances": ciscoAtmConnInfoMIBCompliances,
       "ciscoAtmConnInfoMIBCompliance": ciscoAtmConnInfoMIBCompliance,
       "ciscoAtmConnInfoMIBGroups": ciscoAtmConnInfoMIBGroups,
       "ciscoConnInfoConfMIBGroup": ciscoConnInfoConfMIBGroup,
       "ciscoP2pConnsMIBGroup": ciscoP2pConnsMIBGroup,
       "ciscoP2pEndpointsMIBGroup": ciscoP2pEndpointsMIBGroup,
       "ciscoP2pIntEndpointsMIBGroup": ciscoP2pIntEndpointsMIBGroup,
       "ciscoP2mpConnsMIBGroup": ciscoP2mpConnsMIBGroup,
       "ciscoTotalConnsMIBGroup": ciscoTotalConnsMIBGroup,
       "ciscoTotalEndpointsMIBGroup": ciscoTotalEndpointsMIBGroup}
)
